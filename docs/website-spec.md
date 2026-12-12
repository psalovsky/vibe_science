# Vibe Science website — specification and handoff

Date: 2026-12-06. English-only public site. Owner: Pavel Salovskii, psalovsky@gmail.com, https://github.com/psalovsky.

## Purpose
An illustrated open-science magazine for researchers, students, engineers, AI builders and curious young readers. Serious about evidence; accessible and inviting. No unverified findings presented as discoveries.

## V1 information architecture
- Home: illustrated hero, purpose, calls to explore and propose an idea.
- Research: responsive cards linking to canonical GitHub discussions, curated descriptions and scientific status for the initial eight entries; future issues use a safe generic card and an unclassified research status.
- Manifesto: principles and full repository README.
- Oracle: community project concept and open implementation call (issue #6).
- Join: contribution instructions, repository, initiator email and GitHub profile.

## Visual system
Dark navy and graphite (#101b2c, #17263a), mint (#73eed8), violet (#b8a7ff), light text; editorial typography and generous spacing; grid, orbital paths and original vector/CSS scientific motifs. The initial eight illustrations are conceptual artwork, not data visualizations or scientific evidence. Each research card uses a distinct motif. No remote image dependency, no paid font, no tracker. Responsive layout, keyboard focus, descriptive link labels, reduced-motion support.

## Implementation
Static HTML/CSS/JavaScript served from /docs via GitHub Pages. No server, API key, build dependencies or Oracle backend in V1. GitHub Issues are the source of truth for discussions. Fetch the public issues API at page load, paginate up to 10 pages (1,000 API items), exclude pull requests, render new issues as plain text, link to GitHub, and show a static initial catalog on API/network/rate-limit failure or without JavaScript. GitHub open/closed state is a discussion state, not evidence of scientific validation. Curated card titles, summaries and scientific status for the initial entries are manually maintained. New discussions appear on a page reload if the public API succeeds; there is no real-time push or scheduled sync. Only public Vibe Science issues are read. A card without `data-issue` (currently the Talaris flying-disc journal) has no GitHub discussion and links to its external public site.

## Acceptance checks
- Page loads from a subpath and assets use relative URLs.
- Eight initial topics available without JavaScript, including Oracle.
- Future public issues visible after reload; PRs excluded; API text safely rendered; API failure retains catalog.
- Search, navigation, external links, contact and mobile layout work.
- No private repository data, credentials or unsupported scientific claims.
- Verify Pages deployment and mobile/desktop browser rendering after activation.

## Deployment
Repository Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main → Folder: /docs → Save.
Expected URL: https://psalovsky.github.io/vibe_science/
Deployment is not confirmed merely by committing files. Pages settings must be enabled and the URL verified.
