# Teddy Mountain website

Official public website for the Teddy Mountain iPhone app. GitHub Pages serves the root of `main` at https://falsalama.github.io/TeddyMountain-Support/.

No build step, framework, executable JavaScript, analytics bundle or third-party font service is required.

## Pages and local checks

- `index.html`: game-led homepage and App Store download.
- `games.html`: released games and clearly labelled development previews.
- `create-a-character.html`: picture, sticker and sound guide.
- `parents.html`: compatibility, pricing, privacy and developer answers.
- `support.html` and `privacy.html`: permanent App Store support links. Keep these paths.
- `404.html`: helpful missing-page response, excluded from indexing.

Run `python3 scripts/check-site.py` for content, metadata, internal-link, image, structured-data and sitemap checks. Preview locally with `python3 -m http.server 8080 --bind 127.0.0.1`.

The layout has mobile and desktop rules, native keyboard-operable disclosure controls, visible focus styles, a skip link and reduced-motion support. Browser and device usability still need manual review; static checks do not measure rendering or Core Web Vitals.

## Publishing

Review the intended diff, run the checks, push to `main`, and verify the GitHub Pages deployment reached the pushed revision. Fetch the public pages, sitemap and assets to confirm they are live. A source push alone is not deployment evidence.

## Search and answer-engine content

Every public page has its own title, description and canonical URL. JSON-LD identifies the app, its actual App Store record, developer and website. Breadcrumbs mirror the visible navigation; parent FAQ markup mirrors the visible answers. There are no invented ratings, reviews or awards.

- `sitemap.xml` lists the six public canonical pages. Update `lastmod` when a page's substantive content changes, not on every unrelated edit.
- Submit https://falsalama.github.io/TeddyMountain-Support/sitemap.xml through the Google Search Console URL-prefix property for this exact website and Bing Webmaster Tools. Preserve the homepage Google verification meta tag after verification. Publication alone does not establish submission or indexing.
- `llms.txt` is an optional supplementary factual summary, not a search or AI ranking mechanism. Keep it aligned with visible content.
- A robots file inside this project subdirectory cannot control crawlers. Robots directives belong at `https://falsalama.github.io/robots.txt`, outside this repository. No blocking root directive was found during the 13 September 2026 audit.
- Do not add fabricated schema ratings to pursue app rich results. Valid structured data does not guarantee a search feature, ranking, AI citation or recommendation.

## Notify participating search engines

The text verification file is intentionally served publicly inside this website's path. It proves control of this project directory for IndexNow; it grants no access to hosting or the GitHub account. Preserve it when publishing.

After changed pages are live, notify IndexNow by naming only those pages:

```sh
python3 scripts/submit-indexnow.py index.html games.html
```

The script verifies the published key first and accepts only canonical URLs from this site's sitemap. HTTP 200 confirms receipt; HTTP 202 confirms receipt with key verification pending. Neither response establishes crawling, indexing or ranking. IndexNow notifications are shared by participating search engines and do not replace Google Search Console. Protocol: https://www.indexnow.org/documentation.

## Content and artwork

The site uses Teddy Mountain's actual app artwork, with WebP versions and lazy loading below the fold. No new imitation characters or stock gameplay screenshots are used.

App details were checked against Apple's UK listing on 13 September 2026: version 1.0, free download, designed for iPhone, iOS 17.6 or later. Keep release claims, schema, the parent answers and `llms.txt` in sync when the App Store version changes. Rabbit Rally, Attic Crawl, Skateboard Street, Cabbage Patch and Slime Slap are development previews until released. Do not infer availability from local app code.

Age ratings and purchase prices should be checked in the user's local App Store. The public site does not claim a numerical age rating or a fixed optional purchase price.

The substantive privacy policy dated 26 June 2026 was preserved. Check it against app behavior whenever data handling changes; a visual redesign does not change the policy date.

- Contact: dannygriffin@yahoo.com
- App Store: https://apps.apple.com/gb/app/teddy-mountain/id6760923488
