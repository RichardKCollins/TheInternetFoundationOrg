# Methods and lessons: archiving theinternetfoundation.net

Prepared mostly by an AI (Grok Bot) for Richard Collins, December 29, 2026. Provided as is, with no warranty or promises.

## Tools and versions

1. GNU Wget 1.25.0, used for the rendered HTML pages, page requisites, and media files, with WARC output (ISO 28500) and CDX indexes.
2. pandoc 3.1.11.1, used for the Markdown reading copies.
3. Python 3.13 with BeautifulSoup, used only for small glue scripts.
4. curl, used for the initial survey.
5. git and the GitHub CLI (gh), used only to store the result in the existing repository.
6. wordpress-export-to-markdown (npm) was not used.

## Commands

Survey, about one request per second:

    curl -sS -D - https://theinternetfoundation.net/index.php?rest_route=/
    curl -sS -D - "https://theinternetfoundation.net/index.php?rest_route=/wp/v2/posts&per_page=100&context=view"

REST capture, done with tools/fetch_rest.py because the REST API needs pagination through X-WP-TotalPages. It waits 1 second between requests and saves exact bodies and headers.

Rendered pages and requisites, WARC:

    wget --mirror --page-requisites --no-verbose --adjust-extension --convert-links=no --wait=1 --random-wait --domains=theinternetfoundation.net,www.theinternetfoundation.net --reject-regex '(wp-admin|wp-login|xmlrpc\.php|/feed|feed=|replytocom=|[?&]share=|wp-json|/embed|oembed|\?s=|preview=)' --user-agent='Mozilla/5.0 (archival copy for site owner Richard Collins; Grok Bot)' --warc-file=warc/theinternetfoundation.net-2026-12-29 --warc-cdx --directory-prefix=wget-mirror https://theinternetfoundation.net/

This ran from 9:39 AM to 10:52 AM CT and downloaded 3,890 files.

Missing pages and media, listed in capture/supplement-urls.txt:

    sh tools/fetch_media_wget.sh capture/supplement-urls.txt capture theinternetfoundation.net-2026-12-29-supplement

Content build:

    python3 tools/build_content.py https://theinternetfoundation.net .
    python3 tools/pipe_tables_to_lists.py
    python3 tools/build_manifest.py . https://theinternetfoundation.net

The Markdown reading copy uses:

    pandoc -f html -t 'markdown+raw_html-native_divs-native_spans-pipe_tables-grid_tables-multiline_tables-simple_tables' --wrap=none

## What was custom glue and why

1. tools/fetch_rest.py (81 lines): paginates the REST API and saves exact responses. wget could also fetch these URLs, but the script records X-WP-Total and headers per page.
2. tools/build_content.py (150 lines): writes one HTML body and one Markdown file per post or page, calls pandoc, and writes the index, comments, categories, tags and users files.
3. tools/pipe_tables_to_lists.py (67 lines): converts literal Markdown pipe tables in the reading copies to lists.
4. tools/build_manifest.py (118 lines): writes manifest.tsv with SHA-256 hashes.
5. tools/fetch_media_wget.sh (12 lines): runs wget on a list of URLs with WARC output.
6. tools/fetch_html.py (56 lines) and tools/fetch_media.py (75 lines): early custom fetchers. The HTML fetcher was stopped after 253 pages when the plan changed to wget with WARC. The media fetcher was started at the same time as the HTML fetcher and stopped right away so the site would see about one request per second. Neither is needed to rebuild the archive.
7. tools/clean_html_for_markdown.py was an earlier preprocessing experiment that removed interface elements. It was dropped and is not included, because Richard Collins's AI session interface markup is research material and must stay.

The glue scripts take a site URL or folder where useful and contain no GitHub-specific logic.

## What failed or was retried

1. /wp-json/, robots.txt, sitemap.xml, wp-sitemap.xml and /feed/ returned 404 because pretty permalinks are disabled. The REST API works through /index.php?rest_route=/ and feeds through /?feed=rss2.
2. The www host did not respond during the survey.
3. REST links are relative (/?p=ID), so the first HTML fetch failed until the site URL was added. That fetcher was then stopped in favor of wget.
4. The media library reports X-WP-Total 108 but returns 60 items. Comments report 33 but return 31. Ordering by id did not reveal more items.
5. The first supplemental wget run saved media files without their folders. Those files were moved aside outside this archive, and the run was repeated with --force-directories --no-host-directories, which kept the wp-content/uploads/YYYY/MM paths. The first attempt's WARC is kept as capture/warc/theinternetfoundation.net-2026-12-29-supplement-flat-first-attempt.warc.gz.
6. wget --mirror did not reach 5 pages that are not linked from the crawled pages (page ids 2, 5, 8, 23 and 28) and did not reach 71 media files, mostly 150x150 thumbnails and unattached library images. They were fetched from a URL list.
7. An earlier Markdown conversion replaced thumbnail names incorrectly, leaving a control character in image links. That conversion was replaced by the pandoc pipeline, and a scan found no control characters.
8. pandoc escapes dollar signs and rewrites div wrappers, and drops empty button and form elements. For that reason each Markdown file also contains the exact HTML body verbatim.

## How integrity was checked

1. Counts of returned REST items were compared with X-WP-Total: posts 1,355 of 1,355, pages 8 of 8, categories 74 of 74, tags 4 of 4, users 2 of 2, media 60 of 108, comments 31 of 33.
2. All 1,355 posts and 8 pages were found in the wget mirror.
3. Every content HTML body was compared byte-for-byte with content.rendered in the REST JSON: 1,363 of 1,363 identical. The HTML embedded in the Markdown files was also identical for all 1,363.
4. The REST bodies were compared with the rendered pages saved by wget. 1,295 matched verbatim after whitespace normalization, 25 differed only in the loading="lazy" attribute, and 43 differed only where the theme changes loading="lazy" to fetchpriority="high" on the first image. The text matched in every case. The REST body is the stored content; the rendered page is kept in the WARC.
5. All 60 media library originals are present and their byte sizes equal the filesize recorded by WordPress.
6. WARC files passed gzip -t.
7. The November 2025 backup in backup/all_posts.json and backup/all_pages.json matches today's REST copy exactly for all posts and pages.
8. manifest.tsv records SHA-256 for every file.

## Known limits

1. Public data only. Drafts, private items, menus, and the official WXR export are not included. The WXR export is pending until Richard can get the wp-admin login from his son.
2. 48 media items and 2 comments are counted but not publicly returned.
3. Images referenced from private webmail draft URLs and files hosted on other sites were not downloaded.
4. The Markdown reading copies are not exact; the HTML bodies are.

## How to rerun on any WordPress site

1. Find the REST root. Try /wp-json/. If that returns 404, try /index.php?rest_route=/.
2. Fetch every page of posts, pages, media, categories, tags, users and comments with per_page=100, following X-WP-TotalPages, about one request per second.
3. Run wget --mirror --page-requisites with --warc-file and --warc-cdx, restricted to the site's domain, excluding wp-admin and login pages, with --wait=1 --random-wait.
4. Compare the media files and pages found with the media library and the REST lists, and fetch any missing public files with wget --input-file and --force-directories.
5. Build content files with tools/build_content.py SITE_URL ROOT_DIR, then tools/build_manifest.py ROOT_DIR SITE_URL.
6. Verify hashes, counts, and body equality as described above.
