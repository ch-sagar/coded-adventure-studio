# TCA VRS Explainer Production Skill

**Version:** 2.3.1 (stored in the skill frontmatter)  
**Canonical skill:** [`SKILL.md`](SKILL.md)

This package carries TheCodedAdventure's short-form technology-video workflow across compatible AI assistants. The production rules live in one skill and a set of referenced handbook files. Small adapter notes explain how to place that same package in different products.

## Use and update

1. Keep this folder as the canonical copy in your GitHub repository.
2. Install or upload the same package in the assistant you use. Follow its adapter note; a GitHub repository does not automatically install or activate a skill in every product.
3. When improving the standard, edit this canonical folder once, update the version and change log, commit every changed Markdown file to `main`, then reinstall/update the package in each assistant. Sync workspace instruction/handbook edits to the matching canonical file here before committing. Do not edit platform-installed copies as the source of truth.
4. To avoid duplicate versions, remove or replace the installed skill with the same stable name, `tca-vrs-explainer-production`, when updating it.

The package is self-contained. `SKILL.md` points to the accompanying `references/` files using relative paths. The current TCA voice preset is in `references/tca-production-profile.md`; provider setup is not required by the core skill.

## Files

- [`SKILL.md`](SKILL.md): portable workflow and mandatory quality rules.
- [`references/`](references/): detailed content, visual, audio, production, and change-control standards.
- [`adapters/`](adapters/): product-specific setup notes; these do not redefine production standards.

## Platform support

The content is platform-neutral. Skill discovery, supported file formats, account eligibility, and installation are product-specific and can change. See the current adapter notes and each product's official documentation. Where a product does not load skills natively, attach the package's `SKILL.md` and needed references to its project/workspace or paste the skill into its equivalent instruction field.

## License and sharing

Choose and add a repository license before public redistribution. The handbook includes TCA brand references and production preferences; keep attribution and do not include third-party media assets without permission.
