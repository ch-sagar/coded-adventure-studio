#!/usr/bin/env python3
"""TCA render QA: flags unchanged holds, blank frames and output-format drift.

Usage:
    python3 scripts/qa_check.py path/to/video.mp4 [--max-hold 4.0] [--fps 5]

Requires ffmpeg/ffprobe on PATH and numpy.

What it checks (see references/04-production-qa-and-delivery.md):
  * Holds: runs of consecutive sampled frames whose content barely changes
    for longer than --max-hold seconds. Ambient motion is not separated from
    real change here, so a flagged hold is a prompt for a human look, not a
    verdict.
  * Blank frames: sampled frames that are almost uniform (near-empty panels,
    black gaps between scenes).
  * Format: 1080x1920, 30 FPS, H.264 video and AAC audio (default export).

Exit code is 0 when no issues are found, 1 otherwise.
"""
import argparse
import json
import subprocess
import sys

import numpy as np

SAMPLE_W, SAMPLE_H = 108, 192  # 1/10 of export size, enough to see motion
CHANGE_THRESHOLD = 1.0          # mean abs diff (0-255) below this = "unchanged"
BLANK_STD = 3.0                 # frame std-dev below this = "blank"


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_format", "-show_streams", path],
        check=True, capture_output=True, text=True,
    ).stdout
    info = json.loads(out)
    streams = info.get("streams", [])
    video = next((s for s in streams if s["codec_type"] == "video"), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    num, den = (video["r_frame_rate"].split("/") + ["1"])[:2]
    return {
        "duration": float(info["format"]["duration"]),
        "width": int(video["width"]),
        "height": int(video["height"]),
        "fps": float(num) / float(den),
        "video_codec": video["codec_name"],
        "audio_codec": audio["codec_name"] if audio else None,
    }


def sample_frames(path, fps):
    """Yield grayscale frames at `fps` as float arrays, downscaled."""
    cmd = [
        "ffmpeg", "-v", "error", "-i", path,
        "-vf", f"fps={fps},scale={SAMPLE_W}:{SAMPLE_H},format=gray",
        "-f", "rawvideo", "-pix_fmt", "gray", "-",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    frame_bytes = SAMPLE_W * SAMPLE_H
    frames = []
    while True:
        buf = proc.stdout.read(frame_bytes)
        if len(buf) < frame_bytes:
            break
        frames.append(np.frombuffer(buf, dtype=np.uint8).astype(np.float32))
    proc.wait()
    return frames


def find_runs(flags, min_len):
    """Return (start, end) index pairs of True runs at least min_len long."""
    runs, start = [], None
    for i, f in enumerate(flags + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            if i - start >= min_len:
                runs.append((start, i))
            start = None
    return runs


def analyse(path, max_hold, fps):
    meta = probe(path)
    issues = []

    # Format checks against the default export.
    if (meta["width"], meta["height"]) != (1080, 1920):
        issues.append(f"resolution {meta['width']}x{meta['height']}, expected 1080x1920")
    if round(meta["fps"]) != 30:
        issues.append(f"frame rate {meta['fps']:.2f}, expected 30")
    if meta["video_codec"] != "h264":
        issues.append(f"video codec {meta['video_codec']}, expected h264")
    if meta["audio_codec"] != "aac":
        issues.append(f"audio codec {meta['audio_codec']}, expected aac")

    frames = sample_frames(path, fps)
    if len(frames) < 2:
        raise SystemExit(f"could not decode frames from {path}")

    # Holds: consecutive frames that barely change.
    diffs = [np.abs(frames[i + 1] - frames[i]).mean() for i in range(len(frames) - 1)]
    unchanged = [d < CHANGE_THRESHOLD for d in diffs]
    min_run = int(round(max_hold * fps))
    holds = []
    for start, end in find_runs(unchanged, min_run):
        holds.append({
            "from_s": round(start / fps, 1),
            "to_s": round((end + 1) / fps, 1),
            "length_s": round((end + 1 - start) / fps, 1),
        })
        issues.append(
            f"unchanged for {(end + 1 - start) / fps:.1f}s at {start / fps:.1f}s"
        )

    # Blank frames: nearly uniform content (empty panels, gaps).
    stds = [float(f.std()) for f in frames]
    blanks = [round(i / fps, 1) for i, s in enumerate(stds) if s < BLANK_STD]
    if blanks:
        issues.append(f"{len(blanks)} near-blank sampled frames (first at {blanks[0]}s)")

    return {
        "file": path,
        "duration_s": round(meta["duration"], 1),
        "resolution": f"{meta['width']}x{meta['height']}",
        "fps": round(meta["fps"], 2),
        "holds": holds,
        "blank_frame_times_s": blanks,
        "issues": issues,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--max-hold", type=float, default=4.0, help="seconds an unchanged composition may last")
    ap.add_argument("--fps", type=float, default=5.0, help="sampling rate for analysis")
    args = ap.parse_args()

    report = analyse(args.video, args.max_hold, args.fps)
    print(json.dumps(report, indent=2))
    sys.exit(1 if report["issues"] else 0)


if __name__ == "__main__":
    main()
