# LYT Writer

A one-off web app from Linking Your Thinking. Freewrite on a blank page, then Clip it into Obsidian.

- Before any change, read the LYT Writer notes in Nick's own instructions for the design record and UX rules. The look comes from the LYT Linear Calendar (themes Play, Soft Paper, LYT Mode; fonts Recursive, Atkinson Hyperlegible Next, Familjen Grotesk).
- The clip handoff is ported line for line from `obsidianmd/obsidian-clipper` (`src/utils/obsidian-note-creator.ts`, `string-utils.ts`, `clipboard-utils.ts`). Keep it that way: when the clipper changes its handoff, port the change. Keep `NOTICE` and the MIT notice in `web/index.html`. Never use Obsidian's logo or the Web Clipper name as branding.
- Only `web/` is published. Pre-launch noindex lives in three places (robots.txt, meta tag, netlify.toml); remove all three at launch.
- The Unlock switch, the theme names and the pass come from the LYT Linear Calendar and LYT Pass. Keep them the same in all three. Never put an unlock code or a signing secret here.
- This repo is public. Keep private notes, vault paths and anything personal out of it.
- Check every change with Playwright at 1280 and 390 wide in all three themes, with the clip URI and clipboard content captured, before pushing. `python3 test/unlock.py` covers Unlock, LYT Pass and the clip.
