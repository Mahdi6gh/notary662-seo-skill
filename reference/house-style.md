# House style

The post is raw HTML in `post_content`, built in this order (build.py assembles it):

1. One `<style>` block from `assets/style.css` (all classes live under `.n662tm`). Colors: navy `#170088`, deep navy `#0c0052`, gold `#d3b574`, dark gold `#a8873d`, red warning `#c0262d`, muted text `#55557a`.
2. `<article class='n662tm'> … </article>` — the body you write.
3. The digit-free tool loader (only if there is a tool).
4. In-content JSON-LD: Article + HowTo + FAQPage. Rank Math adds BlogPosting/Breadcrumb by itself and the site auto-adds an ItemList from the TOC, so do not add those.

## Article skeleton (top to bottom)

| Block | Markup | Notes |
|---|---|---|
| Hook | `<p class="lead"><strong>short real-life scene</strong> … main keyword in bold …</p>` | Reel-style opening: a concrete situation in one or two sentences, then the promise |
| Last reviewed | `<p style="color:#55557a;font-size:.92em;margin-top:-.4em">آخرین بررسی و به‌روزرسانی: <time datetime="YYYY-MM-DD">۲۵ آبان ۱۴۰۵</time></p>` | Persian date in text, ISO in `datetime` |
| Quick answer | `<div class="quick"><strong class="t">{{BOLT}}پاسخ کوتاه</strong><p>…</p></div>` | 2–4 sentences that answer the search query outright (featured-snippet target) |
| Persona split | `<div class="persona"><div><b>اگر … هستید</b>بخش‌های <a href="#…">…</a> …</div><div><b>اگر وکیل یا مشاور املاک هستید</b>…</div></div>` | Novice vs professional, each with jump links |
| TOC | `<nav class="toc" aria-label="فهرست مطالب"><strong>فهرست مطالب</strong><ol><li><a href="#id">…</a></li>…</ol></nav>` | One item per H2 |
| Sections | `<h2 id="xx-name">۱. …</h2>` | 12–15 H2s, numbered with Persian digits, ids share a prefix |
| Tool | `<h2 id="xx-tool">` + `<div class="tool" id="xx-calc">` | See below |
| FAQ | `<h2 id="xx-faq">` + `<div class="faq"><details>…</details></div>` | 10–14 questions from real user questions |
| Office section | `<h2 id="xx-662">۱۵. … دفترخانه ۶۶۲</h2>` + CTA box | Soft pitch: when the office can do it faster/cheaper |
| Related posts | `<div class="refs"><h4 style="margin-top:.4em">مطالب مرتبط</h4><ul><li><a href="…">…</a></li></ul></div>` | 5–8 internal links |
| Legal sources | `<div class="refs"><h4 style="margin-top:.4em">مستندات قانونی</h4><ul>…</ul><p style="font-size:.85em;color:#55557a;margin:.4em 0 0">عکس‌های زمینه تصاویر از Unsplash (Name، Name) با ویرایش دفترخانه ۶۶۲.</p></div>` | Law names, article numbers, بخشنامه numbers and dates |
| Author box | copy from `example/body.html` | «نویسنده و تأیید حقوقی: لیلا فرج‌زاده، سردفتر…» + link to the about page |

Typical middle sections (adapt to the topic): what it is · difference from similar concepts (table) · conditions (checklist) · which authority/path (infographic) · step-by-step (HowTo source) · special cases · documents · cost and time (with current fees) · sample text/templates · tool.

## Components

Copy exact markup from `example/body.html`. Summary:

- **Note:** `<div class="note">{{NOTE}}<p>…</p></div>`; **warning:** `<div class="note warn">{{WARN}}<p>…</p></div>`
- **Checklist:** `<ul class="chk"><li>{{CHK}}<span><strong>…:</strong> …</span></li>`; a blocking condition: `<li class="req">{{CHK}}<span><span class="req-tag">مانع</span>…</span></li>`
- **Steps (HowTo source):** `<ol class="steps"><li><h3>name</h3><p>text</p></li>…</ol>` — exactly this shape, one `<p>` per step, because build.py parses it. Set `meta.howto_section` to the id of the H2 above the list.
- **Table:** `<div class="tbl"><table><thead>…</thead><tbody>…</tbody></table></div>`
- **Case / sample text:** `<div class="case"><h4>…</h4><p>…</p></div>` — use for real-life scenarios and for sample petitions (blanks as «…»).
- **Figure:** `<figure class="fig"><img loading="lazy" src="…webp" alt="keyword-rich description" width="900" height="560" decoding="async"><figcaption>…</figcaption></figure>`; tall infographics use `class="fig tall"` with the real height.
- **FAQ item:** `<details><summary>question?</summary><div class="a"><p>answer</p></div></details>` — exactly this shape (build.py parses it into FAQPage). Answers stand alone in 1–3 sentences.
- **Emphasis for must-know:** `<span class="must">…</span>`; office number: `<span class="n662">۶۶۲</span>`.

## Interactive tool

```html
<div class="tool" id="xx-calc">
<h3>question the reader has</h3>
<div class="tg">
<label>question 1<select name="xx-a"><option value="">انتخاب کنید…</option><option value="yes">بله</option><option value="no">خیر</option></select></label>
…
</div>
<div class="tres" aria-live="polite">گزینه‌ها را انتخاب کنید.</div>
<div data-tooljs="{{TOOLJS}}" hidden></div>
</div>
```

tool.js finds `#xx-calc`, listens to `change`, writes HTML into `.tres`, and always ends with a `<small>` disclaimer that the final decision is with the authority. No digits in select values. Numbers inside strings are fine (they go through HTML escaping and the site filter only turns them Persian).

## CTA and contact (fixed)

```html
<div class="cta">
<h3 style="color:#d3b574;margin-top:0">دفتر اسناد رسمی <span class="n662">۶۶۲</span> تهران</h3>
<p>one line tailored to the topic</p>
<p><a class="btn btn-gold" href="https://www.notary662th.ir/reservation/">ارسال مدارک و رزرو نوبت</a><a class="btn btn-glass" href="https://wa.me/989196625662" rel="nofollow noopener" target="_blank">واتساپ</a><a class="btn btn-glass" href="https://ble.ir/09196625662" rel="nofollow noopener" target="_blank">بله</a></p>
<div class="contact">
<div class="ci"><span><b>نشانی دفترخانه</b>تهران، بلوار حقانی، چهارراه جهان کودک، نرسیده به گاندی شمالی، پلاک ۶۷، طبقه همکف</span></div>
<a href="tel:+982188195217"><span><b>تلفن</b><bdi dir="ltr">۰۲۱ ۸۸۱۹ ۵۲۱۷</bdi></span></a><a href="https://wa.me/989196625662" rel="nofollow noopener" target="_blank"><span><b>واتساپ و بله</b><bdi dir="ltr">۰۹۱۹ ۶۶۲ ۵۶۶۲</bdi></span></a></div>
</div>
```

Never put a `<div>` inside an `<a>` (wpautop breaks it); use `<span>`/`<bdi>`.

## Writing and SEO rules

- Title (post title / H1): main keyword first, then the sub-intents, year in Persian, e.g. «افراز ملک مشاع چیست؟ شرایط، مراحل …، هزینه و نمونه دادخواست (۱۴۰۵)».
- Rank Math title ≤ ~65 chars: «keyword ۱۴۰۵؛ a، b، c». Meta description ~150–160 chars, keyword at the start, list of what the reader gets.
- Main keyword in: the hook, the quick answer, the first H2, at least one image alt, and the FAQ.
- Every long-tail keyword gets its own H2/H3 or FAQ question.
- Use Persian digits in visible text; ZWNJ (نیم‌فاصله) correctly (می‌شود، سند‌ها → سندها، درخواست‌ها).
- Short paragraphs, plain words, explain every legal term the first time. Cite article numbers in bold: `<strong>ماده ۱ قانون افراز و فروش املاک مشاع</strong>`.
- Fees: state the figure, the source بخشنامه and its date, and that it can change.
- Internal links: 6–10 contextual links in the body plus the related-posts box; link anchors are descriptive keywords, not «اینجا».
- E-E-A-T: last-reviewed date, author box, legal sources box, real-case examples.
