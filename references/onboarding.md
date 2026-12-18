# Setup

Runs once, the first time the skill is used. It writes `profile.md` and `brand.json` next to
`SKILL.md`. Three questions, each with a default. Most people finish in a minute.

## How to ask

- One question at a time, multiple choice, the recommended answer first. Use the
  AskUserQuestion tool if the client has one; otherwise number the options and accept a number.
- "Skip" or "you pick" means the default.
- Don't ask for anything you can find yourself, such as which image tools are connected.
- One line per option, no long explanations.

## Question 1: look

> How should your thumbnails look?
>
> 1. **Phil's style** (recommended). Big smiling face, 2 to 5 word hook with one word in a gold
>    box, 3D app icons, dark glow or clean light background.
> 2. **Like a channel I like.** Paste a YouTube channel link.
> 3. **My own brand.** Paste your colors and font, or a link or file with your brand kit.

- **1:** copy `references/styles/phil-style.json` to `brand.json`.
- **2:** open the channel's Videos tab in a browser tool and look at the 10 newest thumbnails.
  Write down the pattern the same way the style guide does: face or not, words per hook,
  highlight color, background, icons, layout. Don't download or copy their images, and don't
  copy their logo, name or catchphrases. Save the pattern under "Style notes" in `profile.md`
  and the colors in `brand.json`, starting from the Phil preset for anything you can't see.
  Show it in five short lines and ask "Look right?"
- **3:** take their hex colors and font, fill them into a copy of the Phil preset, and save it as
  `brand.json`. If they give a brand kit file or link, read the values from it. Ask only for
  what's missing: a highlight color and a dark or light background.

## Question 2: your face

> Should your face be in the thumbnails?
>
> 1. **Yes** (recommended). Send one or two clear photos of your face: a public image link, or a
>    file path on this computer.
> 2. **No face.** Icons, screens and words only.

For "yes":

- Public links go straight to the image tool. For a local file, ask once whether it's OK to
  upload it to the image service. If not, the composite route (`compose.py`) still works offline.
- For the composite fallback, a photo with the background removed works best (PNG with
  transparency). Ask whether they have one. If not, say they can make one for free (macOS
  Preview or Photos, Canva, or any background remover) and carry on without it.
- Save the paths and links in `profile.md` under "Photos". Store files in a `photos/` folder next
  to `SKILL.md`; `.gitignore` keeps them private.

## Question 3: image tool

> Which image tool should I use?
>
> 1. **Check what's connected** (recommended). I'll look for an image tool already in this
>    session.
> 2. **Google Gemini** (I have an API key).
> 3. **OpenAI** (I have an API key).
> 4. **No AI images.** Build them from my photo and a plain branded background with the free
>    script.

Follow `references/image-tools.md` for each choice. Never ask the user to paste an API key into
the chat. Ask them to set it as an environment variable and tell you its name.

## profile.md template

```markdown
# Thumbnail profile

Set up: YYYY-MM-DD. Look: Phil's style | like <channel> | my own brand

## Face
- In thumbnails: yes             # yes | no
- Expression: big smile showing teeth
- Photos (sent to the image tool): <links or paths>
- Cutout for the offline fallback: <path to transparent PNG, or none>

## Image tool
- Tool: <connected tool name | gemini | openai | none>
- API key variable: <name, never the key itself>
- Cost per image: <price, checked YYYY-MM-DD>

## Style notes
(the pattern from a channel they like, or extra rules)

## Picks
(dated: what they kept, what they dropped, their words, A/B/C test results)
```

## After setup

Say in one line what was saved, and that they can say "redo my thumbnail setup" any time. Then go
straight on with the thumbnails they asked for.
