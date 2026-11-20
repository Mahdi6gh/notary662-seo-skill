# Images

Every article gets real, conceptual, nicely edited images with the office logo — not plain stock photos and not AI art.

- 1 **hero** photo composite (900×560) — also the featured image.
- 1–2 more photo composites (900×560) for key sections.
- 1 **infographic** (900 wide, any height) for the main decision/path or the steps.

Name them `<slug-short>-<topic>.png`, e.g. `efraz-hero.png`, `efraz-masir.png`. Save final PNGs in the user's project folder under `<slug>-images/`; keep the HTML sources in the scratchpad work folder.

Logo: `https://www.notary662th.ir/wp-content/uploads/2020/09/LFZ-lOGO.png`. Font: Vazirmatn (Google Fonts, already imported in the CSS).

## Photo composite

1. Find a photo: WPVibe `search_images` (Unsplash) with English keywords for the concept (land survey, keys, documents, apartment building, handshake, gavel…). Pick one with empty space on the left and no readable foreign text.
2. Download it into `<workdir>/photos/` with `curl -L -o photos/hero.jpg "<url>&w=1400"`.
3. Copy `assets/photo.css` and `assets/templates/photo-hero.html` into the work folder. Edit: background image path, the gold kicker (`.k`), the H1 (gold `<span>` on the keyword), one-line `<p>`, 3–4 chips, and the credit `Photo: <Name> / Unsplash`.
4. Render with headless Chrome (no Playwright/PIL on this PC). Use forward-slash paths (`cygpath -m`); a backslash path fails:

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=8000 --force-device-scale-factor=1 --window-size=900,560 --screenshot="$(cygpath -m "$OUT/efraz-hero.png")" "file:///$(cygpath -m "$WORK/efraz-hero.html")"
```

5. Look at the PNG with Read before using it: text not cut off, logo chip visible, face/subject not hidden under the text.

## Infographic

1. Copy `assets/info-base.css` and `assets/templates/infographic-3col.html` into the work folder.
2. Keep the brand header (name + logo), a big navy H1 with a gold part, a subtitle naming the law, the content (columns, numbered steps, myth/fact cards…), a red-bordered note for the key condition, and the navy footer with `notary662th.ir` and the phone number.
3. Render as above with `--window-size=900,<height>`; set the height to the content (start at 1100, then crop by re-rendering with the measured height so there is no empty band at the bottom).

## In the article

```html
<figure class="fig"><img loading="lazy" src="https://www.notary662th.ir/wp-content/uploads/YYYY/MM/<name>.webp" alt="keyword-rich description" width="900" height="560" decoding="async"><figcaption>…</figcaption></figure>
```

Use the real rendered height for infographics (`class="fig tall"`). Credit the Unsplash photographers in the legal-sources box. After the user uploads, set the hero as featured image and give it alt text and a title.
