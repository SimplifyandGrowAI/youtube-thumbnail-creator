# Thumbnail style guide

Layout rules that hold for any channel, and where they come from. The user's own picks
(`profile.md`, "Picks") and brand (`brand.json`) override anything here.

## Where the rules come from

In November 2026 we looked at the 10 newest thumbnails on each of three AI-tutorial channels:
Nate Herk (https://www.youtube.com/@nateherk), Jack Roberts
(https://www.youtube.com/@Itssssss_Jack) and Greg Isenberg
(https://www.youtube.com/channel/UCPjNBjflYl0-HQtUvOx0Ibw). The counts are from screenshots, so
treat them as a sample of 30, not a measurement. Nothing was downloaded. These are patterns to
learn from; don't copy any creator's images, logo, name or catchphrases.

| Pattern | Nate Herk | Jack Roberts | Greg Isenberg |
|---|---|---|---|
| Face in frame | 8 of 10 | 4 of 10 | 9 of 10 |
| Words in the headline | 0 to 3 | 1 to 3 | 1 to 5 |
| A number or dollar figure as the headline | 5 of 10 | 1 of 10 | 1 of 10 |
| One word in a colored box | 1 of 10 | none | 5 of 10, always yellow |
| App icons as 3D tiles | Most | 9 of 10 | Model logos as glowing circles or tiles |
| Background | Clean light, or dark with a glow | Flat color or dark | Home office, slightly blurred |

## 1. Hook: 2 to 5 words, or none

All three channels stay at 5 words or fewer. An icon-only concept counts, as long as the icons
say the idea alone. The hook adds to the title and never repeats it: a title like "I Paid Claude
$1, $10, $100, and $1,000" puts only "$1" and "$1,000" on the image.

## 2. The face

- Expression: smiling at the camera, or pointing at the object. Unless the profile says
  otherwise, ask for a big smile that shows teeth; closed-mouth or wry looks tend to get sent
  back.
- Three poses repeat: smiling at the camera with the face to one side; behind a laptop, centered,
  with logos on both sides and arrows into the laptop; pointing at the object.
- Size: head and shoulders take 35 to 50% of the frame width. The face is never smaller than
  about a quarter of the frame height.
- Side: right or center. Keep the bottom-right corner clear of key detail, since YouTube puts the
  video length there.

## 3. One visual idea

Each thumbnail has one metaphor: two laptops, a versus split, a crowned logo, a cloud with an app
icon. Pick one per concept.

| Pattern | What it looks like |
|---|---|
| Versus split | Red X and green check, OLD and NEW labels |
| Switch layout | Logo left, logo right, face center behind a laptop, curved arrows into it |
| Laptop screen | A laptop showing a numbered flow or the finished result |
| Big app tile in a scene | One large 3D app icon in a folder, cloud or on a podium |
| Logos around the face | Several tool logos radiating from the face with arrows |
| Hand-drawn arrow | From the headline to the object |
| Before and after | Messy on one side, clean on the other |

If nothing fits, use the switch layout. It fits most tutorials.

## 4. Type

- Heavy rounded sans, sentence case or all caps, white on dark or black on light. Avoid condensed
  Impact-style lettering.
- Highlight one word at most, in a colored box (`highlight_box` in `brand.json`).
- Headline at the top, across about 60% of the width, big enough to read at 320 x 180.

## 5. Color and contrast

- Two background families: dark with a colored glow, or clean light. Use both across a set so the
  options don't all look alike.
- Brand colors from `brand.json`. Logos keep their real colors.
- White text gets a dark glow or sits on a dark area. Check it at phone size.

## 6. Accuracy

A number on a thumbnail needs a source: the video shows it, or the user can back it up. No money
promises on a tutorial unless the video shows the result.

## Lessons from real picks

- A file name (for example `AGENTS.md`) as the main object got dropped. It means nothing to a
  beginner, where an app logo or a familiar object does.
- Concepts where the model invented lettering on an app tile got dropped. Check every logo, and
  paste the real icon when one comes out wrong.
- Keep at least one light-background option in a set, even if the user picked dark last time, so
  the A/B/C test can still teach something.

## What to avoid

- Condensed fonts and document collages.
- More than one highlighted word.
- Text in the bottom-right corner.
- A face that doesn't look like the person. Use their real cutout instead.
