# George Landscaping website

Static site for George Landscaping (Port Jefferson Station, NY). It is served by Cloudflare Workers static assets (see wrangler.jsonc; .assetsignore keeps tools/README out).

To regenerate the pages: `python3 tools/build.py . https://george-landscaping-site.terrylmontgomery.workers.dev` (this needs Python 3; the images in assets/ are kept as they are).
