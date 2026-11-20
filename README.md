# Notary662 Article Skill v2.0

An installable, Markdown-based workflow skill for Persian legal SEO content. The core entrypoint is `SKILL.md`. Existing user-supplied style, legal facts, publishing notes, image conventions and sitemap are preserved in `reference/` and `assets/style.css`.

## Usage
Place the `notary662-article-v2` folder in your AI client's skills directory and load `SKILL.md` according to that client's skill instructions. Access to web search and WordPress/WPVibe requires separate connected tools and authorization.

## Safety workflow
Local research → local draft and QA → user approval → optional WordPress draft → separate explicit user approval → publish. No site modification occurs just because this skill is loaded.

## Note on original files
The user supplied seven source files; the referenced original build script and complete example source were not supplied. This skill is usable as an instruction/workflow package but not a standalone one-command WordPress publisher.
