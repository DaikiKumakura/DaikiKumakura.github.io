# Daiki Kumakura — research portfolio

[Website](https://daikikumakura.github.io/) · [Blog archive](https://daikikumakura.github.io/blog/archive/) · [Glossary and tools](https://daikikumakura.github.io/reference.html) · [Astro 編集ガイド（日本語）](web/README.md)

This repository builds Daiki Kumakura’s research portfolio, articles, reference pages and software guides. Python generates the content in `site/dist/`. Astro builds the portfolio sections in `web/dist/`. The [integration script](web/tools/overlay.py) combines them in **`site/dist/`**, the directory published to GitHub Pages.

## Build and preview

Run these commands from the repository root in Bash. The [Pages workflow](.github/workflows/pages.yml) uses Python 3.12 and Node.js 22. Use a current Node.js 22 release (22.19.0 or later) with npm.

```sh
python -m pip install -r site/requirements.txt
npm ci --prefix web
python -B -m unittest discover -s site -q
bash web/build.sh --strict-translations
python -B web/tools/check.py
python -m http.server 8000 --bind 127.0.0.1 --directory site/dist
```

Open `http://127.0.0.1:8000/`. Run one build at a time to avoid mixing output from different builds. Keep generated HTML out of Git.

To inspect drafts and scheduled articles locally, run `python -B site/build.py --preview`. This replaces the integrated output with the Python preview, marked `noindex`. Rebuild with `bash web/build.sh --strict-translations` before checking the full site.

## Where to edit

| Content | Source |
| --- | --- |
| Home, CV, Research, Blog, Publications, Packages and Talks | [Astro pages](web/src/pages/) and [shared navigation](web/src/data/site.ts) |
| Articles, translations, figures and downloads | [Article folders](site/content/articles/) |
| Glossary, tools, catalogs and editorial policy | [Reference folders](site/content/reference/) |
| Publication and software records | [site.json](site/content/site.json) and the [Astro data sync](web/tools/data.py) |
| Article layouts, styles and consent controls | [Templates](site/templates/) and [assets](site/assets/) |
| Content generation and search metadata | [build.py](site/build.py) and [seo.py](site/seo.py) |

## Write and translate an article

Create a draft using a lowercase, hyphenated slug. This example starts with an English original.

```sh
python -B site/build.py new article-slug --lang en --title "Article title"
```

1. Edit `site/content/articles/article-slug/en.md` and `meta.json`. Choose `tutorial`, `note`, `essay` or `paper` (a working paper). Place shared code, figures and downloads in `shared/`.
2. Add `ja.md` and a `locales.ja` entry with a title and summary. Compare the text, equations, numbers and qualifications in both versions. For mathematical notation, set `math` to `true` and use `\(...\)` or `\[...\]` in the body. Map symbols in titles, summaries and key findings through `tex` in the metadata.
3. Record the review using the **translation** language. For a Japanese original, reverse `en` and `ja` in this example.

```sh
python -B site/build.py review-translation article-slug --lang ja
```

The review fingerprint covers the original text, its locale metadata except `seo_title` and `seo_description`, and shared files. Review the translation again after changes. Strict builds reject stale reviews. Check edits to the translation itself manually.

The original is served at `/writing/<slug>.html`. A translation adds `-ja` or `-en` before `.html`. Each citation uses the title and URL of the displayed version. Keep existing slugs stable.

### Schedule publication

Set `draft` to `false` after review. To delay publication, set `publish_at` to a timestamp with a time zone, such as `2027-01-12T09:00:00+09:00`, and set `date` to the same local date. Without `publish_at`, a non-draft is eligible immediately. Moving an existing article into the future takes its URL offline until it becomes eligible again.

**Source files, figures and downloads are public as soon as they are pushed to this repository.** Scheduling only controls inclusion in the built site.

Published slugs in [the topic list](web/src/pages/blog/_topics.txt) appear in Archive. Others appear in Posts. The home page links to the three most recent articles across both lists, with translations where available. The Japanese index is `/writing-ja.html`.

## Reference pages and research records

- **Reference pages.** Add `meta.json`, `en.md` and `ja.md` under `site/content/reference/<slug>/`. Set `updated` and provide `title`, `summary`, `seo_title` and `seo_description` in both locales. Optional `faq` entries supply questions and answers. Use `related_articles` for relevant article slugs. Links appear when the articles are public.
- **URLs.** The `kind` values `term`, `tool`, `catalog` and `policy` select `/glossary/`, `/tools/`, `/catalog/` and `/about/` respectively. English uses `<slug>.html` and Japanese uses `<slug>-ja.html`. Assign glossary topics in `REFERENCE_TOPICS` in [build.py](site/build.py).
- **Tool data.** `python -B site/make_tool_data.py` extracts the anti-PD-1 exposure explorer’s data from the companion ZIP. [The data test](site/test_tool_data.py) checks the values against the article table.
- **Publications.** Link to `/publications/#<id>`. Keep summaries consistent with the DOI record and publication type. The article category `paper` does not add a publication record.
- **Software.** Provide the slug, headline, summary, links and Japanese status, description and note in `site.json`. The package lists are `/packages/` and `/software-ja.html`. Detail pages use `/software/<slug>.html`. Use `related_articles` to connect software and articles.

## Discovery and privacy

- **Search and citations.** Optional article fields `seo_title` and `seo_description` customize search previews while preserving the visible heading. Check `seo_warnings` for length, missing social cards and reference formatting. Use APA-style references in citation order. Keep localized canonical URLs, language alternates and citation metadata consistent.
- **Social cards.** Place a 1200 × 630 `og.png` in the article folder. The build falls back to the first figure or the site card. [make_og_cards.py](site/make_og_cards.py) accepts a slug, `--live` or `--default` and uses Pillow and, for SVG rendering, Microsoft Edge.
- **Indexes.** `sitemap.xml` and `sitemap-pages.xml` describe the same portfolio pages. `sitemap_index.xml` combines the latter with documentation sitemaps listed in `EXTRA_SITEMAPS`. Keep the Bing verification tag and the Google verification file in [static assets](site/static/).
- **Feeds and text exports.** `feed.xml` uses the original language. `feed-en.xml` and `feed-ja.xml` prefer the requested language. `feed-r.xml` includes full English articles marked `r_feed`. `llms.txt` and `llms-full.txt` provide short and expanded text indexes.
- **Analytics.** After consent, [analytics.js](site/assets/analytics.js) uses known referrers or allowed campaign sources for `ai_referral_*` events. These events count identifiable visits. Citation counts require separate reports. Keep the [privacy notice](site/templates/privacy.html) and [consent tests](site/test_analytics.cjs) in sync.

## Deploy and verify

Before pushing, run the full build and compare the result with the live site. These checks need network access.

```sh
python -B web/tools/check.py --live
python -B site/check_dropped_urls.py
```

The first check flags disappearing non-article URLs. The second warns about missing live articles. Review those warnings even though the workflow allows deployment to continue.

A push to `main` triggers the [Pages workflow](.github/workflows/pages.yml). It also supports manual runs and schedules builds at 09:07, 09:37, 13:07, 13:37, 18:07 and 18:37 JST, plus an hourly run at minute 17. Publication occurs at the next successful eligible build. Scheduled times are approximate.

After deployment, the workflow compares live article URLs and the sitemap with the uploaded artifact, then checks for changes to notify IndexNow. Check the run and the affected live pages. Notification does not guarantee indexing.

### Existing URLs and rollback

[Python](site/build.py) and the [Astro overlay](web/tools/overlay.py) preserve older links using redirect pages with canonical and fallback links. Redirect pages stay out of the sitemap.

| Former URL | Destination |
| --- | --- |
| `/home.html` | `/` |
| `/about.html`, `/cv.html`, `/profile.html` | `/cv/` |
| `/research.html` | `/research/` |
| `/publications.html`, `/publication_jpn.html`, `/publication.html` | `/publications/` |
| `/activities.html`, `/activity.html` | `/talks/` |
| `/gallery.html`, `/link.html`, `/writing.html` | `/blog/archive/` |
| `/software.html` | `/packages/` |
| `/japanese.html` | `/index.html` |

Legacy `/ja/` and `/en/` section pages also redirect. `/education.html` points to `/talks/#teaching`, but the current Talks page has no matching anchor. `/article/article_00.html` remains retired.

To roll back, revert the relevant commit, rebuild and verify the deployment and live URLs. Preserve shared Git history.

## Third-party artwork

The self-hosted favicon’s source and license are recorded in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Keep the notice with the asset.
