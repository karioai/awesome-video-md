# Contributing

Thanks for helping build the motion layer for AI agents.

## Ground rules

1. **Describe, don't copy.** A VIDEO.md describes a style in your own words and values. Don't include logos, footage, frames, audio, artwork or font files from the brand.
2. **Previews star fictional products.** Every preview video must be an original video for a made-up product (use `.example` domains).
3. **Ground it in the videos.** Check values against the reference videos; [`tools/`](tools/README.md) helps.
4. **Open an issue before a PR** for a new style, so we don't duplicate work.

## Adding a new style

1. Copy an existing file, for example `video-md/linear/VIDEO.md`, into `video-md/<brand>/VIDEO.md`.
2. Fill in the tokens and the seven sections from [SPEC.md](SPEC.md). Keep every number in the tokens and refer to it from the prose.
3. Add 2–5 public video URLs to `references` in the frontmatter.
4. Add a `preview.gif` (≤ 6 MB, 480px wide, 6–10s) and `preview.mp4` made from your file.
5. Add the entry to the README collection table.

## Checking values against the videos

Use [`tools/measure.py`](tools/README.md): it finds the cuts in a video and fits `cubic-bezier()` curves to tracked moves. The full workflow, the reference videos for each brand and the accuracy notes are in [tools/README.md](tools/README.md).

Never commit footage. Only the numbers go into VIDEO.md.

## Style guide for VIDEO.md prose

- Write as a motion designer briefing another: short, prescriptive sentences.
- Explain intent ("linear drifts so the camera feels like it was already moving"), and put the values in the tokens.
- Scenes describe order of events using token references, not raw numbers.
