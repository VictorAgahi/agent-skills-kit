---
name: seo
description: Optimize for search engine visibility and ranking. Use when asked to "improve SEO", "optimize for search", "fix meta tags", "add structured data", "sitemap optimization", or "search engine optimization".
license: MIT
tags: frontend
metadata:
  author: web-quality-skills
  version: "2.0"
---

# SEO optimization

Technical SEO, on-page optimization and structured data, based on Lighthouse SEO audits and Google Search guidelines.

## Evidence-led audit

1. Run live Lighthouse SEO and Agentic Browsing checks when available (Chrome DevTools MCP: `lighthouse_audit`; otherwise Lighthouse CLI for the SEO category) to localize rendered-page failures.
2. Inspect what Lighthouse cannot establish: response headers, redirects, `robots.txt`, sitemap coverage, canonical consistency across templates, structured-data eligibility, Search Console evidence when the user gives access.
3. Keep technical crawl and index findings apart from content quality and authority. Never invent ranking-factor weights, ranking percentages or promised ranking changes. A Lighthouse SEO score covers a subset of technical checks, not a ranking prediction.
4. Fix the source, re-run the same checks; for indexation or ranking outcomes, report that search-engine validation is still pending.

Core Web Vitals: link measured evidence from skill `web-perf`.

## Technical SEO

- **robots.txt**: allow crawling, block only private areas (`/admin/`, `/api/`), never resources needed for rendering (CSS, JS), declare `Sitemap:`.
- **Meta robots**: `noindex` only where intended; never on important pages. Snippet controls (`max-snippet`, `max-image-preview`) when needed.
- **Canonical**: absolute, self-referencing on canonical pages, consistent across templates.
- **Sitemap**: only canonical, indexable URLs; at most 50,000 URLs or 50 MB per file, an index beyond; `lastmod` updated when content changes; submitted in Search Console.
- **URLs**: HTTPS, lowercase, hyphens not underscores, short (rough proxy: under 75 characters), readable words over `?id=` parameters. No mixed `http://` resources.

## On-page SEO

- **Title**: unique per page, topic near the start, brand when it helps distinguish the result. 50 to 60 characters is a linting proxy, not a limit: Google truncates by rendered width. Google may also rewrite the title link from headings and anchors even when `<title>` is short: investigate accuracy and consistency instead of shortening ([title-link guidance](https://developers.google.com/search/docs/appearance/title-link)).
- **Meta description**: unique, matches the content, with a reason to click; about 150 to 160 characters as a proxy only (snippets depend on query and device, and Google may pick page text).
- **Headings**: a descriptive primary heading and an unambiguous hierarchy without skipped levels; do not fail a page only for having more than one valid `<h1>`.
- **Images**: descriptive file names and alt text, `width`/`height`, compressed WebP/AVIF, below-the-fold `loading="lazy"`.
- **Internal links**: descriptive anchor text (never "click here"), links to relevant pages, breadcrumbs, broken links fixed.
- **Mobile**: `<meta name="viewport" content="width=device-width, initial-scale=1">`, tap targets around 48px, body text around 16px.
- **International**: `<html lang>`, and `hreflang` alternates for every language plus `x-default`.

## Structured data (JSON-LD)

When schema markup is requested or an audit finds an issue, read [the structured data reference](references/STRUCTURED-DATA.md) (Organization, Article, Product, FAQ, Breadcrumb, validation links). Describe visible, accurate content only, never a claim added just for a rich result; use the most specific type; keep identifiers and absolute URLs stable; validate the rendered output (valid syntax does not guarantee eligibility or display).

## Agentic browsing and AI discoverability

Three separate things: **Lighthouse Agentic Browsing** measures whether an assistant can understand and use the rendered page (accessibility tree, optional `llms.txt`, WebMCP registrations and forms); **search indexing and ranking** cannot be inferred from it; **AI ingestion or citation** is product-specific and unproven by a browsable page. Semantic HTML, descriptive labels, crawlable content and accurate metadata serve all three. Add WebMCP tools only for useful actions the user wants to expose, validated with Lighthouse.

Crawler controls are per user agent, never a blanket "AI bot" rule:

| Control | Purpose | Effect of blocking |
|---|---|---|
| `OAI-SearchBot` | ChatGPT search discovery | Content left out of ChatGPT summaries and snippets; link and title may still surface |
| `PerplexityBot` | Perplexity search indexing | Not indexed for Perplexity results |
| `Claude-SearchBot` / `Claude-User` | Claude search / user-directed retrieval | May reduce search visibility / blocks user-requested retrieval |
| `Google-Extended` | Some Gemini training and grounding uses | No effect on Google Search inclusion or ranking |

Training crawlers (`GPTBot`, `ClaudeBot`) are distinct from search and user-fetch ones; `GoogleOther` is generic, not an AI-search switch. Names and consequences change: check the vendors' pages ([OpenAI](https://help.openai.com/en/articles/12627856-publishers-and-developers-faq), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers), [Anthropic](https://privacy.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Google](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)).

`llms.txt` is an experimental proposal, not a standard: add it only on request or for a documented consumer, never ahead of crawlability and content, never as a ranking or citation factor, never duplicating the sitemap.

## Audit checklist

- **Critical**: HTTPS; robots.txt allows crawling; no `noindex` on important pages; unique titles; descriptive primary heading, logical hierarchy.
- **High**: meta descriptions; sitemap submitted; canonicals set; mobile-responsive; Core Web Vitals passing.
- **Medium**: structured data; internal linking; image alt text; descriptive URLs; breadcrumbs; Agentic Browsing failures reviewed when agent access matters.
- **Ongoing**: Search Console crawl errors and insights, sitemap updates, broken links, ranking monitoring.

Tools: Search Console, PageSpeed Insights, Rich Results Test, Lighthouse (live or CLI), a crawler such as Screaming Frog. Reference: [Google Search Central](https://developers.google.com/search), [Schema.org](https://schema.org/).
