# Null Overflow — studio redesign (Nov 2026)

Static HTML/CSS/JS. No Node process, no build step on the server: fits cPanel's process limits.

## What's in here
| Path | What it replaces on the live site |
|---|---|
| `index.html` | old Next.js homepage |
| `work/`, `services/`, `about/`, `faq/`, `contact/` | old pages of the same URL (titles, descriptions, canonical URLs and FAQ JSON-LD kept) |
| `lab/index.html` | the lab index only. **`/lab/01/`…`/lab/12/` and `/lab/blog/` are NOT replaced** — they keep running on the existing `_next/` files |
| `capabilities/index.html` | now a redirect to `/services/` |
| `assets/site.css`, `assets/site.js`, `assets/img/*.webp` | new (no name clashes with the live `assets/lab/`) |
| `og-image.png` | new social-share image (overwrites the old one) |
| `_build/` | the generator (`python3 _build/build.py`). **Do not upload.** |

## Deploy steps (cPanel, `public_html`)
1. Back up `public_html` (File Manager → compress → `site-backup-YYYYMMDD.zip`).
2. Upload everything except `_build/` and this README, overwriting.
3. **Delete the old RSC payload files** for the replaced pages: `index.txt`, `work/index.txt`, `about/index.txt`, `contact/index.txt`, `capabilities/index.txt`, `lab/index.txt`, `services/index.txt` (if present). Otherwise the old CRT header inside the lab games can soft-navigate to the *old* homepage instead of loading the new one.
4. Add to `.htaccess` (above any existing rewrite rules):
   ```
   Redirect 301 /capabilities/ /services/
   ```
5. Files must be `644`, folders `755`.
6. Check: `/`, `/work/`, `/services/`, `/lab/`, `/lab/06/` (a game still loads), `/faq/`, then Search Console → request indexing for `/`.

## Your photo
Drop a portrait at `assets/img/rudhvish.webp` (4:5, ~900×1125) and replace the `<div class="ph">RP</div>` in `index.html` and `about/index.html` with
`<img src="/assets/img/rudhvish.webp" width="900" height="1125" alt="Rudhvish Patel">` — or ask Claude to do it.
