<!-- LOVABLE:BEGIN -->
> [!IMPORTANT]
> This project is connected to [Lovable](https://lovable.dev). Avoid rewriting
> published git history — force pushing, or rebasing/amending/squashing commits
> that are already pushed — as it rewrites history on Lovable's side and the
> user will likely lose their project history.
>
> Commits you push to the connected branch sync back to Lovable and show up in
> the editor, so keep the branch in a working state.

## What Lovable manages

Rules outside this block are the project's own. Change the pieces below in
Lovable, not by hand. With the [Lovable MCP](https://mcp.lovable.dev)
connected, `send_message` asks Lovable to do it; otherwise ask the user to
use the editor.

- **Database.** Do not add or edit `supabase/migrations/` or `drizzle/`.
  Ask Lovable to change the schema.
- **Generated files.** Do not edit a file whose header says it is automatically
  generated.
- **AI gateway.** Keep model calls on Lovable's gateway, and keep
  `LOVABLE_API_KEY` out of browser code.
- **Connectors.** Lovable provides native connectors. `list_connectors` shows
  which are enabled; `get_connector_setup_url` only returns the dashboard link. When a
  connector is enabled, calls go through the connector gateway and need
  `LOVABLE_API_KEY`. When Lovable does not provide one, users can bring their
  own key and store it in Secrets.
- **Secrets.** Lovable manages them. Do not put secret values in the repo.
<!-- LOVABLE:END -->

## Posters
- Posters are prebuilt 2160x2880 PNGs made by `scripts/build_libur_*.py` (Pillow) and uploaded as assets; the page only shows and downloads them. Why: crisp HD downloads without browser rendering differences. To change poster text, edit the script, rerun, upload a fresh asset and switch the import.

## Poster scripts
- Collab posters share one frame: `scripts/build_libur_collab.py` builds header, photos and footer above its `# --- content` marker, and other collab scripts exec that part and draw only their own content. Why: one place to change the shared Beauty x Cowok identity.
- Story posters (9:16, 2160x3840) exec the lifted collab frame and re-lay it on the taller canvas: header pushed down, footer lifted, the ribbon's last row repeated to the bottom edge. Why: Instagram's story bars must not cover the branding or the contact rows.
- Price slides read their rows and the discount rule from `scripts/harga_promo.py` (tested by `scripts/test_harga_promo.py`); `scripts/build_harga_beauty.py` only draws, for both brands (one theme per brand); per-section and per-row exceptions (section discount maps, no-discount rows, hand-set promo prices) live in `harga_promo.py`; with the frame inputs gone, `HARGA_BASE`/`SYARAT_BASE` lift the finished slide and repaint only the card. Why: prices change in one place and the rule stays tested.
- The page shows one poster at a time behind compact group and slide dropdowns in `src/routes/index.tsx`. Why: the owner does not want posters stacking down the page.
- Poster images use intrinsic width/height and automatic display height; story slides specify their taller height for both rendering and download labels. Why: preserve 9:16 stories without squeezing them into the feed ratio.
- Promo slides that share the cover's background exec `scripts/build_promo_collab.py` above its `# --- offer` marker and draw only their own content. Why: the cover background and frame stay defined once.
- Editable Cowok portfolios live in `src/components/pakem-cowok.tsx`, rendering uploaded photos locally to a 2160x2880 canvas and preparing a PNG before download; static posters remain prebuilt. Why: changing photos and capster names needs instant, private previews without replacing existing posters.
- The editable Cowok portfolio copies its header and gold ribbon from the existing Cowok poster asset. Why: preserve the owner's established logo, wordmark and contact identity.
- Documentation posters (`scripts/build_dokumentasi_beauty.py`) copy the Beauty header rows and scalloped footer pixel for pixel from the existing Beauty poster and lay real salon photos edge to edge between them, no decorative frame; photos, labels, title and date are constants at the top of the script. Why: the owner's header and footer identity must not change, and the middle should show the day's own footage.
- The Beauty magazine/grid video (`scripts/build_video_dokumentasi_majalah.py`) is shown on the page as a looping MP4 asset (a slide with a `video` field in `src/routes/index.tsx`), re-uploaded after each re-render; the one-photo-at-a-time cut (`scripts/build_video_dokumentasi_carousel.py`) stays in Files only. Why: the owner wants to watch and download it in the preview.
- The first-cut Beauty documentation video is a Files deliverable only: `scripts/build_video_dokumentasi_overlays.py` draws the header/footer/label overlays from the existing Beauty poster and `scripts/build_video_dokumentasi.sh` holds the cut list. Why: the video reuses the unchanged Beauty identity and can be re-cut when photos or labels change.
- Magazine-style Beauty slides (`scripts/build_majalah_beauty.py`) and the magazine video (`scripts/build_video_dokumentasi_majalah.py`) share one page list shape: number, title and photo cells per page, under the same lifted Beauty header and footer. Why: the PNG carousel and the video must show the same pages.
- Salon photos pass through `scripts/beauty_light.py` (bar crop, brightening, cast correction, soft skin and glow, no AI) before any Beauty documentation poster, magazine slide or video uses them. Why: the owner wants one soft beauty-light look everywhere (a strong lift was rejected as too bright), with faces left as photographed.
- New collab posters whose inputs are gone (`scripts/build_contact_center_collab.py`) lift the header rows and the two-brand footer pixel for pixel from the finished collab poster asset and draw only the middle; QR codes use whole-pixel modules and are scan-checked with zbarimg. Why: the Beauty x Barber identity stays identical without the original photo and logo inputs.
- `scripts/build_reminder_promo.py` execs the lifted collab frame (`build_contact_center_collab.py` above its `# --- content` marker, inputs under `COLLAB_DIR`) and draws a dark, photo-free card. Why: the owner wants the reminder cover to look different from the promo cover while keeping the shared header and footer.
- `scripts/build_nail_beauty.py` reads three inputs — `BEAUTY_BASE` (finished Beauty poster), `BEAUTY_PHOTOS` (beauty_light `FSR1.png`/`FSR2.png`) and `BEAUTY_LOGO` (the owner's HD logo) — and its output directory argument must end with a slash. Why: the slide's header artwork comes only from those inputs, and the script concatenates the output path instead of joining it.
- Nail-art photos use a single final cover resize and restrained luminance-only sharpening before branding is composited; downloads serve the prebuilt PNG unchanged. Why: retain nail colour and fine detail without sharpening halos around the logo or degrading downloaded images.
- `scripts/build_nail_beauty.py` draws the nail slides (page 03 is no longer shown); `NAIL_PAGES` picks pages, `NAIL_READY` pages use the owner-retouched photo untouched, `NAIL_LOGO_FROM` lifts the logo from a finished nail slide. `HOURS` holds per-page text (`NAIL_FONTS`); small photos go through `scripts/perbesar_foto.py` (EDSR x3) first. Why: one full-frame layout, and inputs do not persist.
- Downloads go through `src/lib/unduh.ts`: share sheet on touch devices (file prefetched), blob download elsewhere. Why: a plain phone download lands in Files, not the gallery.
