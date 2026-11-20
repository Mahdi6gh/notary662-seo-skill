# Publishing through WPVibe

`site_url` is always `https://www.notary662th.ir`. Table prefix for `wp db query` is `hieyk_` (use `{prefix}`).

## Call budget

The free WPVibe plan allows **100 calls per rolling 24 h**. A full new article costs about 20–30 calls. Save calls:
- Set all Rank Math meta in one `/rankmath/v1/updateMeta` call.
- Do not re-read whole posts; use `/wpvibe/v1/content/search` with a short `pattern`.
- Batch independent calls in one message, but there is no server-side batch: plugin 1.20.5 rejects an `edits` array and `/batch/v1` returns 403. One edit = one call.
- Get the right parameter names the first time: content/search takes `pattern` (plain text, not regex); content/edit takes `old_content`/`new_content`.

## New post

1. `POST /wp/v2/posts` with the body of `b1.json` (title, slug, status, author 6, categories [6], first chunk ending in a marker comment). Note the returned `id`.
2. Put the id into `meta.json` → `post_id`, rebuild so b2/b3 carry it (or edit `post_id` in them).
3. For each remaining chunk: `POST /wpvibe/v1/content/edit` with the body of `b2.json`, `b3.json`…
4. The last call returns `bytes`; it must equal the byte count build.py printed. If not, search for a leftover marker.

Requests near ~20K characters can return 503. build.py splits at 15K characters. After a 503, do not blindly resend: search for the marker with content/search to see whether the edit landed.

## Updating an existing post

- Small change: `content/edit` with a unique `old_content` (match-once).
- Full rewrite: `POST /wp/v2/posts/<id>` with `{"content": chunk1+marker}` then the edits. Keep slug, author 6, and the category.

## Elementor posts

WPVibe prints "built with Elementor" on every call even for normal posts. Check for real: `run_wp_cli post meta get <id> _elementor_edit_mode` (`post meta list` hides underscore keys).
- If it is `builder`, the page renders `_elementor_data`, so editing post_content changes nothing.
  - For a full rewrite: write post_content, then `post meta update <id> _elementor_edit_mode ''` (reversible: set back to `builder`; the old data stays).
  - For "add only the new rulings" on a high-traffic page: patch `_elementor_data` with content/edit using the meta field. The stored text is wp_json_encode'd: Persian as lowercase `\uXXXX`, `<\/p>`, `\"`. Build `old_content` with Python `json.dumps(s, ensure_ascii=True)[1:-1].replace('/', '\\/')`; `new_content` may be raw UTF-8 in the same escaped form.
- After any change run `cache purge`.

## Site gotchas

- **Digit filter:** a site filter turns ASCII digits in post content into Persian digits, including inside `<script>`. Tool JS must go HTML-escaped into `data-tooljs` and run through the digit-free loader that build.py adds. In-content JSON-LD survives; HowTo positions are strings anyway.
- **Rank Math FAQ:** if an older post has a Rank Math FAQ block/meta, delete it (`--force`) when the in-content FAQPage replaces it, so there are not two FAQPage blocks.
- **Rank Math meta** fields: `rank_math_title`, `rank_math_description`, `rank_math_focus_keyword` (comma-separated, first is primary), `rank_math_primary_category`.
- **Media upload:** `upload_media` from URLs times out (host cuts downloads after ~3 s) and files over ~300 KB fail. The user uploads in wp-admin → Media; the site converts to `.webp` at `/wp-content/uploads/YYYY/MM/<name>.webp`. Give every image a unique name.
- **Featured image:** `POST /wp/v2/posts/<id>` `{"featured_media": <media id>}` returns a huge response; that is fine. Verify through the page's `og:image` (it contains `id=<media id>`).
- **Cache:** `run_wp_cli cache purge` clears WP Super Cache, Elementor CSS, the Rank Math sitemap and the object cache.
- Same-domain iframes are allowed (SAMEORIGIN). Docs live at `/docs/` (post type `docs`).
- The Rank Math og:image has a site-wide "play" overlay. Do not change it without the user's yes.

## Live verification (browser pane)

Open `https://www.notary662th.ir/<slug>/?nc=<n>` and run JS that returns: `document.title`, the meta description, `article.n662tm h2` count, `details` count, each img `naturalWidth` (force `loading='eager'` and wait), the parsed JSON-LD types with FAQ/step counts, and the tool's `.tres` text after setting selects and dispatching `change`. Ignore horizontal-overflow warnings caused by wide tables.
