# Search indexing

The homepage and eight curated research overview pages have unique canonical URLs, crawlable HTML, titles, descriptions, and internal links. The sitemap lists those nine pages. GitHub Issues remain the canonical discussion records; the website pages are editorial summaries. Future issues appear in the live catalog; a curated research page and sitemap entry should be added for each selected new direction.

## Google Search Console

1. Open https://search.google.com/search-console/ and add a URL-prefix property for https://psalovsky.github.io/vibe_science/ (not the whole github.io domain).
2. Verify ownership using Google's HTML file method. Obtain the actual verification file from Google and place it in docs/ unchanged. Do not invent a token.
3. Submit sitemap.xml in Sitemaps and request indexing for the homepage via URL Inspection.
4. Check indexing reports and fix any crawl errors. Submission does not guarantee inclusion or ranking.

A robots.txt file governs the origin root, not this project subdirectory; do not assume docs/robots.txt would control the shared github.io host. Use the existing host rules and Search Console to diagnose crawling.
