# Archive of theinternetfoundation.net, captured December 29, 2026

This folder is a self-contained, portable archive of the public WordPress site https://theinternetfoundation.net, owned by Richard Collins, The Internet Foundation. It was prepared mostly by an AI (Grok Bot) for Richard Collins on December 29, 2026.

The archive and tools are provided as is, with no warranty or promises.

All files are plain open formats (JSON, HTML, Markdown, TSV, WARC, and the original media files). They can be read without GitHub, with any text editor, browser, or standard tools such as wget, pandoc, and sha256sum.

## What is in this folder

1. capture/ holds untouched originals.
   - capture/rest-json/ holds the exact JSON responses from the public WordPress REST API, every page of each endpoint, plus response headers in capture/rest-json/headers/ and the fetch log.
   - capture/warc/ holds GNU wget WARC files (ISO 28500, the format used by the Internet Archive) and their CDX indexes.
   - capture/wget-mirror/ holds the same responses saved by wget as ordinary files, so the rendered pages can be opened in a browser.
   - capture/wget.log and capture/wget-media.log are the wget logs.
2. content/ holds Richard Collins's own content in neutral formats.
   - content/posts/ and content/pages/ have, for each item, an .html file that is the exact published body as returned by the REST API, including any pasted AI session interface markup, and a .md file with YAML front matter, the same exact HTML body verbatim, and a Markdown reading copy made by pandoc.
   - content/media/wp-content/uploads/ holds the media files, keeping the original upload paths, including full-size originals and the generated sizes.
   - content/comments.md and content/comments-html/ hold the public comments.
   - content/categories.tsv, content/tags.tsv, content/users.tsv and content/index.tsv list categories, tags, public author display names, and all posts and pages.
   - content/ai-session-interface-captures.tsv lists posts whose published body contains AI session interface capture (research material), with what was found. This markup is kept unchanged.
   - content/third-party-embeds.tsv lists third-party embeds and externally hosted items (iframes, a tweet/X embed, images hosted on other services).
3. wordpress/ holds platform metadata only: site root fields, post types, taxonomies, statuses, and notes about the theme.
4. tools/ holds the small scripts used, described in METHODS-AND-LESSONS.md.
5. manifest.tsv lists every file with its size and SHA-256.

## Counts

1. Posts: 1,355 returned, X-WP-Total 1,355. All published.
2. Pages: 8 returned, X-WP-Total 8.
3. Media library items: 60 returned, while X-WP-Total says 108. The 48 items counted but not returned are not available through the public API. Two attachments referenced in posts (ids 505 and 506) return HTTP 401 from the API and 404 as attachment pages, but their image files are public and were captured.
4. Categories: 74. Tags: 4. Public users: 2 (Richard K Collins and Benjamin Collins).
5. Comments: 31 returned, while X-WP-Total says 33. The 2 comments counted but not returned are not public.
6. Post dates: February 2, 2021 to October 8, 2025 (site time, UTC). Pages date from January 7 to January 9, 2021. Comments date from May 2, 2021 to February 5, 2024.
7. Media files stored: 278 files under content/media/wp-content/uploads/, about 46 MB. All 60 library originals are present and match the filesize recorded by WordPress.
8. Custom post type ppt_viewer (Document Embedder) returned 0 public items.

## Site notes

1. The site is live on WordPress 6.9.12 behind nginx. http:// redirects to https://. The www host did not answer during the survey.
2. Pretty permalinks are off. Posts are at /?p=ID, pages at /?page_id=ID, and the REST API at /index.php?rest_route=/. /wp-json/, /robots.txt, /sitemap.xml, /wp-sitemap.xml and /feed/ return 404. The feeds /?feed=rss2 and /?feed=comments-rss2 work and are saved in capture/rest-json/discovery/.

## Relation to the November 2025 backup

The repository already has backup/all_posts.json and backup/all_pages.json, committed November 8, 2025.

1. Identical: all 1,355 posts and all 8 pages. Every id matches, and the rendered content and modified time of every post and page are exactly the same in the November backup and in today's REST copy.
2. New in this archive: the media files, the 31 public comments, the 74 categories, the 4 tags, the public user display names, the rendered HTML of every post and page, the WARC captures, Markdown copies, the manifests, and the notes.

## Markdown reading copies

The exact body is the .html file, and the same exact HTML is repeated inside the .md file. The Markdown reading copy after it is derived by pandoc. Pandoc rewrites div and span wrappers as fenced divs and drops some empty elements such as empty buttons and forms, so use the HTML body when exactness matters. HTML tables are kept as HTML in the reading copy, and Markdown pipe tables that appear as literal text in pasted material were converted to lists in the reading copy only.

## AI session interface markup

Richard Collins has investigated AI session interface pages since about 2023. Pasted pieces of GPT, ChatGPT, Bard and similar session pages inside these posts are his research material. They are kept exactly as published in content/. content/ai-session-interface-captures.tsv lists 566 posts and pages that contain such markup, labeled "contains AI session interface capture (research material)".

## Third-party material

Third-party embeds are kept as published and listed in content/third-party-embeds.tsv. They include YouTube and other iframes, one tweet/X embed, images hosted on pbs.twimg.com, Google and other services, and 12 image references that point to private Network Solutions webmail draft attachment URLs. Those webmail URLs are not public files on the site and were not downloaded. Files linked on other sites, such as PDFs, were not downloaded. Third-party material remains the property of its owners; no license is claimed on it.

## Not captured

1. The official WordPress export (WXR, from wp-admin Tools > Export or wp export in WP-CLI) is a pending addition. It needs the wp-admin login, which Richard does not have handy; he will ask his son. It would add complete metadata such as menus and authors.
2. wp-admin, login pages, drafts, private posts, and navigation menus (the menu endpoint returns HTTP 401) were not captured.
3. Commenter email addresses and IP addresses are not exposed by the public REST API and are not present.
4. Gravatar avatar URLs, which contain hashes of email addresses, remain in the untouched capture originals and in rendered pages because those are exact copies. They are omitted from content/users.tsv and content/comments.md.
5. 48 media library items and 2 comments are counted by the API but not returned publicly.

## Email addresses

The published text contains email addresses that Richard published himself. They were left in place:

1. RichardCollins@TheInternetFoundation.Org, Richard's own address, in posts 1147, 1149, 1277, 1341, 1976, 3251, 9810, 10188, 14477 and 16346.
2. Addresses of other organizations and people that appear in Richard's published posts: laurent.mell@imt-atlantique.fr (9810), info@nsf.org, archive@noao.edu, info@aura-astronomy.org and thedarkenergysurvey@gmail.com (1242), info@ego-gw.it (1527), atlas-public-web-feedback@cern.ch (7443), gwosc@igwn.org and gwoscworkshop@igwn.org (8586), labarba@fosstodon.org (12739), communities@springernature.com (16247), cbrault@umn.edu (16705), support@grok.x.ai (17060).

No commenter email addresses were found.

## License

Text and data: CC BY 4.0. Code in tools/: MIT. The original site content is Richard Collins's own work. Third-party embedded material is not covered by these licenses.

## How to verify independently

1. Check hashes: from this folder run sha256sum -c, or compare each file's SHA-256 with the sha256 column of manifest.tsv.
2. Check counts: compare the number of items in capture/rest-json/posts, pages, media, categories, tags, users and comments with the X-WP-Total values in capture/rest-json/headers/ and with the counts above.
3. Check bodies: each content/posts/<id>-<slug>.html should be byte-for-byte equal to content.rendered of that post in the REST JSON. On December 29, 2026 this was true for all 1,363 posts and pages, and the HTML embedded in each .md file was also identical.
4. Check WARC files: gzip -t capture/warc/*.warc.gz, and read them with any WARC reader.
5. Compare with the live site or with backup/all_posts.json in this repository.
