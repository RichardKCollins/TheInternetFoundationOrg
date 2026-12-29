# WordPress platform metadata for theinternetfoundation.net

This folder holds platform metadata only. Richard Collins's own writing is in ../content/. Untouched captures are in ../capture/.

## Site

1. Site title: The Internet Foundation
2. Tagline: Solving Global Problems using the Internet
3. Platform: WordPress 6.9.12 (from the generator meta tag in the home page HTML)
4. Server header: nginx/1.14.2
5. Pretty permalinks are disabled. Posts are served at /?p=ID and pages at /?page_id=ID. The REST API is served at /index.php?rest_route=/... ; /wp-json/ returns 404.
6. Theme visible in page source: techfound (body class wp-theme-techfound). No plugin paths were visible in the home page source. The REST index lists namespaces akismet/v1, wp-site-health/v1, wp-block-editor/v1 and wp-abilities/v1.
7. Site timezone reported by the REST index: gmt_offset 0, timezone_string empty, so post dates are UTC.

## Files

1. site-root.json: selected public fields from the REST API root (name, description, url, home, namespaces).
2. types.json: post types registered in the REST API, including the custom type ppt_viewer (Document Embedder), which returned 0 public items.
3. taxonomies.json: category, post_tag, nav_menu, wp_pattern_category.
4. statuses.json: publish.

## Markup notes

1. Rendered post bodies contain no Gutenberg block comments (<!-- wp:... -->); WordPress returns rendered HTML.
2. Many bodies contain pasted interface markup from AI session pages and editors (Draft.js, ChatGPT conversation turns, X web interface, KaTeX). Richard Collins treats these as research material. They are kept unchanged in content/ and listed in ../content/ai-session-interface-captures.tsv.
3. Navigation menus (/wp/v2/menu-items) require authorization (HTTP 401) and are not captured. The official WXR export would include menus.
