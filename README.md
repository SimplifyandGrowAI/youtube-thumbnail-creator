# YouTube Thumbnail Creator

A Claude skill that makes YouTube thumbnail options with your face and your brand. Tell Claude
which video, and it writes at least five concepts, generates them with an AI image model using
your photo, checks each one at phone size, and gives you a contact sheet to pick from.

The default look comes from Phillip Thai's AI tutorial thumbnails: a big smiling face, a 2 to 5
word hook with one highlighted word, and glossy 3D app icons. You can keep that look, match a
channel you like, or use your own brand colors and font.

## What it does

- Reads your video (a link, script, transcript or Tella video) and writes 5 or more concepts.
  Each has a short hook or icons only, one visual idea and a background that varies across the
  set.
- Generates them with your photo so the face is yours, and with your colors.
- Checks every image: is it really you, is the headline spelled right, does it read at phone
  size, is the bottom-right corner clear for YouTube's timestamp.
- Falls back to your real photo when a generated face doesn't look like you.
- Saves the images, a contact sheet and a short README listing each concept.
- Suggests three options for a YouTube Test & compare (A/B/C) test, and remembers which ones
  you liked for next time.

## What you need

- [Claude Code](https://claude.com/claude-code), or another Claude app that supports skills.
- An image tool Claude can use. Any of these works:
  - an image generation tool already connected to Claude (for example through treg, Canva or
    Figma);
  - a Google Gemini API key;
  - an OpenAI API key;
  - none: the free `compose.py` script builds thumbnails from your photo and a plain branded
    background.
- For the script: Python 3 and Pillow (`pip install pillow`). The Inter font (free from Google
  Fonts) looks best; it falls back to Arial Black or another heavy font.

AI images cost a few cents each. In November 2026, Gemini 3 Pro Image through treg was about
$0.03 per image, so a set of six with retries came to about $0.18 to $0.30. Claude tells you the
price and waits for your yes before it spends anything.

## Install

For Claude Code, clone it into your skills folder:

```bash
git clone https://github.com/SimplifyandGrowAI/youtube-thumbnail-creator ~/.claude/skills/youtube-thumbnail-creator
```

## First run

Ask Claude for thumbnails. The first time, it asks three questions:

1. **Look:** Phil's style, like a channel you paste, or your own brand colors and font.
2. **Your face:** yes (send one or two clear photos, as a link or a file) or no face.
3. **Image tool:** let Claude check what's connected, Gemini, OpenAI, or no AI images.

Everything else has a default. Answers are saved in `profile.md` and `brand.json` in the skill
folder, and your photos go in `photos/`. All three stay on your computer and are ignored by git.
Say "redo my thumbnail setup" to change them.

If you use an API key, set it as an environment variable and tell Claude the variable's name.
Don't paste the key into the chat.

## Try it

- "Make thumbnails for my video about Claude Projects."
- "Thumbnail options for this script: ..."
- "Make 6 thumbnails, two of them icons only."
- "I liked t2 and t5. Make three more like t5."

## Rules it follows

- Only your face, or the face of someone who agreed to it. It won't make thumbnails with anyone
  else's likeness.
- It sends only the photos you chose to the image service.
- No made-up numbers or money claims on a thumbnail.
- It never uploads or sets a thumbnail on YouTube or anywhere else. You do that.

## The free script

`scripts/compose.py` works without any AI:

```bash
python3 scripts/compose.py compose --cutout photos/me-cutout.png --text "My new editor" --highlight editor --out t1.png
python3 scripts/compose.py sheet --out sheet.png t1.png t2.png t3.png
python3 scripts/compose.py phone t1.png
```

Leave out `--bg` for a plain dark background with a glow in your brand colors, or add `--light`.
The cutout is a PNG of you with the background removed. macOS Preview or Photos, Canva and most
background removers can make one for free.

## Files

| File | What it holds |
|---|---|
| `SKILL.md` | What Claude reads first: the rules and the steps |
| `references/onboarding.md` | The setup questions and the `profile.md` template |
| `references/style-guide.md` | Layout rules, and patterns from 30 thumbnails by top AI creators |
| `references/styles/phil-style.md`, `phil-style.json` | The default style and its colors |
| `references/prompt-template.md` | How the image prompt is written, with an example |
| `references/image-tools.md` | How to use each image tool |
| `scripts/compose.py` | Builds thumbnails, contact sheets and phone previews offline |

## Works well with

[Tella-Video-Editor](https://github.com/SimplifyandGrowAI/Tella-Video-Editor) edits your Tella
tutorial. Turn on the thumbnail hand-off in its setup and this skill runs after each edit.

## Credits

Made by Phillip Thai ([Simplify and Grow AI](https://github.com/SimplifyandGrowAI)). The style
guide draws on patterns from Nate Herk, Jack Roberts and Greg Isenberg's public thumbnails. This
project isn't affiliated with them.

## License

MIT. See [LICENSE](LICENSE).
