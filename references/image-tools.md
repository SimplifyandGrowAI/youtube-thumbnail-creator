# Image tools

The skill works with any image model that takes reference photos (so the face matches) and
returns a 16:9 image. Prices below were checked in November 2026. They change, so check the
current price before quoting it to the user.

What the tool needs:

- Reference images: one to three photos of the person, as public URLs or uploaded files.
- 16:9 output, at least 1280 x 720 (2K is better; downscale to 1280 x 720 at the end).
- Readable text. Models still misspell headlines sometimes; the check step catches it.

## 1. A tool already connected (the recommended setup option)

Look through the tools in this session for image generation that accepts reference images.
Examples seen so far:

- **treg** (`catalog_search` for "image generation"): Gemini 3 Pro Image through reAPI,
  endpoint `reapi.image-gen.gemini-3-pro-image`, about $0.03 per image at 1K or 2K, charged only
  on success. Call with `model: gemini-3-pro-image-preview`, `size: "16:9"`, `resolution: "2K"`,
  the prompt, and photo URLs in `image_urls` (up to 14). The call returns a task id; poll
  `reapi.tasks.get` with `query: {"id": "<task id>"}` every 5 to 10 s and take the image from
  `output.image_urls`. Output URLs last about 7 days, so save the files right away. The same
  catalog has GPT Image 2.5 (about $0.031 per image), a good second choice if Gemini garbles a
  headline twice.
- **Canva** or **Figma** image generation, if connected. Check that they accept a reference
  photo before relying on them for faces.

Run the tool's own price lookup before a paid run, and quote the total (SKILL.md, rule 3).

## 2. Google Gemini API

The user sets their key as an environment variable (for example `GEMINI_API_KEY`) and tells you
the variable's name. Never ask for the key in chat and never write it to a file.

Use the Gemini API's image generation with the current image model (`gemini-3-pro-image-preview`
in November 2026) and send the reference photos as inline images with the prompt. Read the
current request format in Google's docs before the first call:
https://ai.google.dev/gemini-api/docs/image-generation. Straight from Google it cost about $0.15
per 2K image in November 2026, more than the same model through treg.

## 3. OpenAI API

Same rule for the key (for example `OPENAI_API_KEY`). Use OpenAI's image editing endpoint with
the current GPT Image model, sending the reference photos as input images. Check the current
request format first: https://platform.openai.com/docs/guides/image-generation.

## 4. No AI images (free, offline)

`scripts/compose.py` builds a thumbnail from the person's cutout, a headline and a background.
With no `--bg`, it draws a plain background in the brand colors (dark with a glow, or light with
`--light`). It needs Python 3 and Pillow (`pip install pillow`). This route can't draw scenes or
app icons, but the face is always exact.

## Editing one detail of a finished image

To change one thing (for example the smile) without redrawing the scene, send the finished image
first, then the reference photos, with a prompt like: "Edit the first image. Change only the
expression to a big smile showing teeth. Keep everything else exactly identical." With Gemini
through treg this took one call and kept the scene unchanged.
