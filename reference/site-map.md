> سرنخ تاریخی نسخه ۲؛ وضعیت، شناسه و مقصد را مجدد بررسی کن. فایل example/body.html همراه بسته نیست.
# Existing posts for internal links

Update this list after every publish (id, URL, topic, who links to it). Find any other post with `GET /wp/v2/posts?search=<word>&_fields=id,slug,link`.

| id | URL | Topic | Notes |
|---|---|---|---|
| 46367 | /efraz-melk-mosha/ | افراز ملک مشاع، دستور فروش | Featured 46377. Linked from 46195, 46209, 46356, 44037 |
| 46356 | /eslah-sanad-malekiyat/ | اصلاح سند مالکیت، سند معارض، ماده ۱۴۹ | Linked from ساغر, المثنی, UTM |
| 46209 | /tafkik-arse/ | تفکیک عرصه، سهم شهرداری ماده ۱۰۱ | Has a tafkik/efraz/taghsim tool |
| — | /tafkik-ayan/ | تفکیک اعیان، صورت‌مجلس تفکیکی | |
| 46195 | /adam-hamkari-vorase-melk-varasei/ | ملک ورثه‌ای، عدم همکاری وراث (pillar) | Section #vh-divide = افراز/دستور فروش |
| 44037 | /taghsimnameh-madeh-14-shenase-yekta/ | تقسیم‌نامه ماده ۱۴، شناسه یکتا | Gutenberg blocks |
| 44985 | /sabt-edaa-melki-bedun-tasarof-naghshe-utm/ | نقشه UTM، ثبت ادعای ملکی | |
| 43362 | /سامانه-ساغر/ | سامانه ساغر، اسناد غیررسمی | Was Elementor; `_elementor_edit_mode` set to '' |
| 21981 | /سند-المثنی-و-نحوه-گرفتن-سند-مالکیت-المث…/ | سند المثنی | Persian slug kept |
| 44081 | /tabdil-ray-takhrib-made-100-be-jarimeh/ | تبدیل رأی تخریب ماده ۱۰۰ به جریمه | High traffic, Elementor V3: add only, never rewrite |
| 23245 | (Persian slug) | آشنایی با پیش فروش ساختمان | Overlaps /presell/, /ghanon-pish-foroosh-sakhteman/, /set-up-a-pre-sale-contract/, 23915 — cannibalization risk |

Docs pages often linked:
- /docs/title-deed-article-106-registration-law/ — صدور سند ورثه‌ای
- /docs/single-page-title-deed-for-partitioned-lot/ — سند تک‌برگ قطعات تفکیکی
- /docs/single-page-title-deed-after-transfer/ — تعویض سند پس از انتقال
- /docs/sanad-varase-bedoon-asl-sanad/ — سند ورثه‌ای بدون اصل سند

Fixed pages: /reservation/ (booking + document upload), the about page (link in the author box of `example/body.html`).

Exact URLs with Persian slugs: copy them from an existing article's HTML (e.g. the refs box in `example/body.html` or the eslah post) rather than retyping.
