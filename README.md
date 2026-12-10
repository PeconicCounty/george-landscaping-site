# George Landscaping website

Static site for George Landscaping (Port Jefferson Station, NY). It is served by Cloudflare Pages with no build step, and the output directory is the repo root.

To regenerate the pages: `python3 tools/build.py . https://YOUR-DOMAIN` (this needs Python 3; the images in assets/ are kept as they are).
