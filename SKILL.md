---
name: youtube-thumbnail-creator
description: Make YouTube thumbnail options for a video, with the creator's own face and brand, in the style of top creators. Use when someone asks for thumbnails, thumbnail ideas or options, a thumbnail hook, or "make the thumbnail" for a video. Writes at least 5 concepts, each with a 2 to 5 word hook or icons only, generates them with an AI image model using the creator's photo, checks likeness and spelling, falls back to their real photo cutout when a face drifts, and saves a contact sheet. On first use it runs a short setup (three questions) and saves the answers. Quotes the cost before any paid generation and never uploads a thumbnail without a yes.
---

# YouTube thumbnail creator

Makes 5 or more thumbnail options for one video: short hook, one visual idea, the creator's face,
their colors. It reads the video first, writes the concepts, generates them with whatever image
tool the user has, checks every image at phone size, and hands back a contact sheet to pick from.

## First run: setup

If `profile.md` doesn't exist next to this file, run the setup in
[references/onboarding.md](references/onboarding.md) first. It's three questions with defaults.
Never ask them again once `profile.md` exists. The user can say "redo my thumbnail setup" to
change it.

## Read before the first concept of a session

| Need | Open |
|---|---|
| The user's style, photo and image tool | `profile.md` and `brand.json` (made by the setup) |
| Layout rules that work for every channel, and the patterns from top AI creators | [references/style-guide.md](references/style-guide.md) |
| The default preset, if the user picked it | [references/styles/phil-style.md](references/styles/phil-style.md) |
| How to write the image prompt | [references/prompt-template.md](references/prompt-template.md) |
| Which image tool to use and how | [references/image-tools.md](references/image-tools.md) |

## Rules that never bend

1. Only the user's own face, or the face of someone who agreed to it. Never make a thumbnail
   with another real person's likeness.
2. If a generated face doesn't look like the person (different features, age, ethnicity, teeth,
   hairline), rebuild that one with their real photo cutout through `scripts/compose.py`. Never
   ship a face that only resembles them.
3. Quote the cost and get a yes before any paid generation run: the model, the price per image,
   how many images including retries, and the total.
4. Send only photos the user chose to share (the ones listed in `profile.md`) to an image
   service. Ask before sending any other photo.
5. Never upload, set or publish a thumbnail (YouTube Studio, Tella, social posts) without the
   user's yes for that video.
6. No numbers on a thumbnail that the video or the user can't back up. No money claims on a
   tutorial unless the video shows them.
7. No secrets in files: no API keys, signed URLs or account emails.

## The pass

1. **Read the video.** Title, title options, the hook in the first 30 seconds, what's on screen,
   and the finished result. Use whatever the user gives: a link, a script, a transcript, or a
   Tella video (`get_video` and `get_transcript`). Read the "Picks" list in `profile.md` so you
   repeat what they liked.
2. **Write the concepts.** At least 5, ideally 6. Each one has:
   - a hook of 2 to 5 words, or "icons only";
   - the title it pairs with (the hook adds to the title and never repeats it);
   - one visual idea from the style guide's pattern table;
   - the person's pose and side (smiling to one side, behind a laptop, or pointing), unless the
     profile says no face;
   - a background family (dark glow or clean light). Use both across the set.
   Vary them: at least one versus or switch layout, one icon-only, one with a laptop or phone
   screen, and one with a number only if the number has a source.
3. **Keep hooks short and literal.** No hype words ("insane", "secret"). Accuracy beats drama.
4. **Quote the cost** (rule 3). Typical: 6 images plus up to 4 retries.
5. **Generate.** One image per concept with the tool in `profile.md`, following
   `references/image-tools.md`, 16:9, with the user's reference photos. Save each image to a
   `thumbnails/` folder next to the video's files (or wherever the user says) as
   `tN-<short-hook>.png`, resized to 1280 x 720.
6. **Check every image** at full size and at phone size (`compose.py phone`):
   - the face is the person (compare with the reference photo side by side);
   - the headline is spelled exactly, with one highlighted word at most;
   - the face and headline read at 320 x 180;
   - nothing important sits in the bottom-right corner (YouTube puts the video length there);
   - logos look right, with no garbled extra text or made-up marks.
   Fix by regenerating once with a sharper prompt, or by editing the finished image (see the
   prompt template). If it fails again, use the composite: generate the scene with "no people,
   no text", then `compose.py compose --bg scene.png --cutout <cutout> --text "<hook>"
   --highlight <word>`.
7. **Deliver.** Make a contact sheet (`compose.py sheet`), write `thumbnails/README.md` with a
   table (file, hook, title pairing, visual idea, how it was made, cost), show the sheet, and ask
   which they like and what they'd change.
8. **Remember the pick.** Add a dated line to "Picks" in `profile.md`: what they kept, what they
   dropped, and their words. A change to colors, fonts or photo goes in `brand.json`.
9. **Suggest an A/B/C test.** YouTube Studio's Test & compare takes up to three thumbnails and
   picks a winner by watch time. From the ones they keep, propose three that each try a
   different approach (for example words on dark, words on light, icons only), so the result
   teaches something for the next video. The user starts the test in Studio (rule 5). When they
   share the result, log it under "Picks".

## When something doesn't fit

If the video has no clear visual idea, use the switch layout (logos on both sides, the person
behind a laptop). It fits most tutorials. When two rules conflict, for example a number the user
wants that has no source, ask instead of picking.

Works on its own or after the `tella-video-editor` skill finishes an edit. When called that way,
take the video ID, title options and cold open line from the editor's hand-off and start at
step 1.
