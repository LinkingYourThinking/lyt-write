# LYT Writer

A blank page for freewriting, from Linking Your Thinking. When you're done, **Clip** sends the page into your Obsidian vault, exactly where and how you set it up, in one click.

Live at [lytwrite.com](https://lytwrite.com) (pre-launch, not indexed). lytwriter.com forwards there.

## How it works
- One self-contained page: `web/index.html`. No build step, no server. No account is needed to write or clip.
- The draft, settings and the last 20 clips live in the browser's localStorage. Nothing is sent anywhere except to Obsidian on the same device.
- A clip copies the note to the clipboard and opens an `obsidian://new` (or `obsidian://daily`) link with `&clipboard`, the same handoff Obsidian Web Clipper uses. Obsidian must be installed on the device.
- Destinations: new note, add to a note (top or bottom), or the daily note (top or bottom), each with vault, folder, note name, properties and content. Variables: `{{date}}`, `{{time}}`, `{{title}}`, `{{words}}`, `{{text}}`.

## Unlock and LYT Pass
- The **Unlock** switch in the header is the same one the [LYT Linear Calendar](https://lytlinearcalendar.com/app/) has. Any edition of *Linking Your Thinking* opens 4 themes and 3 fonts; the hardcover opens all 8 themes. They're also under Settings, Look.
- **Trying is free.** A theme or font on trial stays on until the page is reloaded and is never saved.
- **A claim** (edition, order number, email) unlocks at once, on the honor system, and stays in this browser (`lytw.claim`, `lytw.own`). Nothing is sent.
- **"Use this on your other devices"** goes to [lytpass.com](https://lytpass.com/?app=write) with the claim after the `#`. LYT Pass sends people back with `#pass=`, a signed list of their unlocks, which the page checks with LYT Pass's public key (`PASS_KEYS`). If LYT Pass changes its signing key, the new public key has to be added here first.
- If LYT Pass is down, everything here keeps working, including Unlock.

## Tests
`python3 test/unlock.py` checks the header at 11 widths, Unlock, the hand-off to and from LYT Pass, and the clip in every theme. It needs Playwright, Google Chrome and the `cryptography` package.

## Deploy
Repo: `LinkingYourThinking/lyt-write` (renamed from `lyt-writer` on Dec 24, 2026). Netlify publishes `web/` on every push to `main` (`netlify.toml`). Pre-launch, `web/robots.txt`, the robots meta tag and an `X-Robots-Tag` header keep search engines out; remove all three at launch.

## Credit
The clip handoff is adapted from [Obsidian Web Clipper](https://github.com/obsidianmd/obsidian-clipper) (MIT). See `NOTICE`. LYT Writer is not made by or affiliated with Obsidian.
