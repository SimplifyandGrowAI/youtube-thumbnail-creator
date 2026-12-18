# Prompt template

Write one prompt per concept, with the values from `brand.json` and `profile.md`. Keep each part
on its own line so a failed render is easy to fix.

```
YouTube thumbnail, 16:9, 1280x720 composition, ultra sharp, high contrast, made to read on a phone.
PERSON: the person in the reference photos, same face, same hair, same skin tone, [expression
  from profile, default: big warm smile showing teeth], [pose], wearing [shirt].
  Head and shoulders fill about [40]% of the width, placed [right/center].
  Keep the face exactly as in the photos. Do not change ethnicity, age or features.
SCENE: [the one visual idea, with named objects and where they sit].
HEADLINE: the exact text "[2 to 5 words]" in [headline font description, e.g. a heavy rounded
  sans serif like Inter Black], [white / black], top [left], about 60% of the width.
  The word "[word]" sits in a [highlight_box color] rounded box with [highlight_text color] text.
  Spell it exactly. No other text anywhere.
BACKGROUND: [dark: dark_background color with a glow color glow | light: clean warm white].
STYLE: like the top AI YouTube creators: 3D glossy app icons, soft glow, clean shadows, no clutter.
  Leave the bottom-right corner empty. No watermark, no logos except the ones named.
```

- No face (profile says no): drop the PERSON part and add "No people anywhere".
- Icons only: replace HEADLINE with "No words or letters anywhere in the image" and let the
  icons carry the idea.
- Composite fallback: for the background scene, drop PERSON and HEADLINE and add "no people, no
  text". `compose.py` adds the real cutout and the headline.

## Logos

Name logos plainly ("the Claude logo as a coral 3D app tile", "the ChatGPT logo as a
black-and-white tile"). Models draw them close but not exact, and sometimes add made-up letters
or marks. Check each one. If a logo comes out wrong, paste the real icon over it (any image
editor, or `compose.py` with the icon as a second cutout run), or regenerate.

## Example (Phil's style)

```
YouTube thumbnail, 16:9, 1280x720 composition, ultra sharp, high contrast, made to read on a phone.
PERSON: the man in the reference photos, same face, same hair, same skin tone, big warm smile
  showing his teeth, behind an open laptop, centered, wearing a plain tee.
  Head and shoulders fill about 40% of the width. Keep his face exactly as in the photos.
SCENE: a screen-recorder app tile on the left and the Claude logo as a coral 3D tile on the
  right, curved arrows from both into the laptop, which shows a video edit timeline.
HEADLINE: the exact text "My new editor" in a heavy rounded sans serif like Inter Black, white,
  top left, about 60% of the width. The word "editor" sits in a gold #E8B931 rounded box with
  near-black #0E0E10 text. Spell it exactly. No other text anywhere.
BACKGROUND: dark ink #0E0E10 with a blue #188BF6 glow.
STYLE: 3D glossy app icons, soft glow, clean shadows, no clutter. Leave the bottom-right corner
  empty. No watermark, no logos except the ones named.
```
