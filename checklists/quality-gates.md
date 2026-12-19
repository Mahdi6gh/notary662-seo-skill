# Editorial and technical QA gates

## Hard blockers (all must be clear)
- [ ] No unsupported consequential legal statement or misleading legal certainty
- [ ] Current legal validity checked; fees, deadlines, authority and exceptions reviewed
- [ ] No false claim of notary review, firsthand experience or verified outcomes
- [ ] No broken main image, important link, form, calculator or HTML semantics
- [ ] No accidental overwrite, URL change, deletion or site-wide change
- [ ] Exact version explicitly approved before any publication

## Weighted rubric (0–5 each, weighted to 100)
| Dimension | Weight | Checks |
|---|---:|---|
| Legal accuracy and evidence | 25 | Original sources, dates, applicability, caveats |
| Unique usefulness | 20 | Direct answer, actionable examples, genuine added value |
| Search intent and SERP | 15 | Query fit, competitor gaps, realistic scope |
| On-page content | 15 | H1/H2, natural keywords, readability, nonduplication |
| UX and performance | 10 | Mobile, table overflow, LCP, CLS, accessibility |
| Site architecture | 10 | Relevant links, cluster ownership, cannibalization |
| Meta and schema | 5 | Title, description, canonical, JSON-LD consistency |

Score = sum(weight * rating / 5). Target >=85, not a guarantee of ranking. Record N/A and untested items explicitly; never mark untested as passed.

## Preflight
- [ ] Intent/cluster decision and brief approved where needed
- [ ] All sources and sensitive assertions logged
- [ ] Page preview at mobile and desktop widths
- [ ] Tables scroll inside their container; no viewport overflow
- [ ] Images have valid URLs, dimensions, licenses, alt text; hero LCP handling checked
- [ ] Scripts and interactive outcomes tested, including empty/invalid inputs
- [ ] Rank Math output checked for duplicate JSON-LD
- [ ] Internal links resolve and match topic
- [ ] Article date and reviewer claims truthful
- [ ] Exact publish approval recorded

## After approved publication
- [ ] Published status and final URL confirmed
- [ ] Live HTML, title/meta, canonical, schema, images and links checked
- [ ] Unexpected modifications checked against approved diff
- [ ] Rollback/version details preserved
- [ ] Search Console monitoring plan recorded
