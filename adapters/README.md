# Platform setup notes

The skill's production rules stay in the root `SKILL.md`; use the same canonical package across products. These notes only describe how to make the package available to a host assistant. Product interfaces and account eligibility can change, so follow the linked official documentation.

## ChatGPT

Where Skills are available, use **Plugins → Skills → Add → Upload from your computer** and upload the skill ZIP. ChatGPT's Skills availability depends on product/workspace eligibility and settings. If Skills are unavailable, paste the core `SKILL.md` into a Project's instruction field and attach the relevant handbook references as project files.

## Claude / Anthropic

For Claude Code, place this skill folder at `.claude/skills/tca-vrs-explainer-production/` in the repository. Commit that directory so the project skill is versioned with the repo. Claude.ai and Cowork have their own skills area and sync behavior; use that product's supported upload/import flow when working there.

## Google

Gemini Apps can import a skill from GitHub or another platform. Download the skill folder, then in Gemini's Skills page upload that folder or a ZIP containing it. Keep `SKILL.md` at the uploaded folder's root and include only supported text/reference files. Upload availability and file support vary by Gemini surface. Other Google agent runtimes can have distinct setup flows.

## Official setup documentation

- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Claude Code Skills](https://code.claude.com/docs/en/skills)
- [Create and manage skills for Gemini Apps](https://support.google.com/gemini/answer/17094296?hl=en)
- [Transfer skills from other platforms to Gemini Apps](https://support.google.com/gemini/answer/18977944?hl=en)

## Canonical versus installed copies

GitHub is the source of truth. Product installations are deployable copies. When changing the standard, make the change in GitHub first, then replace/update each installed copy using that product's supported flow.
