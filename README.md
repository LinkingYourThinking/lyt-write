# LYT Writer

A blank page for freewriting, from Linking Your Thinking. When you're done, **Clip** sends the page into your Obsidian vault, exactly where and how you set it up, in one click.

Live at [lytwrite.com](https://lytwrite.com) (pre-launch, not indexed). lytwriter.com forwards there.

## How it works
- One self-contained page: `web/index.html`. No build step, no server, no accounts.
- The draft, settings and the last 20 clips live in the browser's localStorage. Nothing is sent anywhere except to Obsidian on the same device.
- A clip copies the note to the clipboard and opens an `obsidian://new` (or `obsidian://daily`) link with `&clipboard`, the same handoff Obsidian Web Clipper uses. Obsidian must be installed on the device.
- Destinations: new note, add to a note (top or bottom), or the daily note (top or bottom), each with vault, folder, note name, properties and content. Variables: `{{date}}`, `{{time}}`, `{{title}}`, `{{words}}`, `{{text}}`.

## Deploy
Repo: `LinkingYourThinking/lyt-write` (renamed from `lyt-writer` on Dec 24, 2026). Netlify publishes `web/` on every push to `main` (`netlify.toml`). Pre-launch, `web/robots.txt`, the robots meta tag and an `X-Robots-Tag` header keep search engines out; remove all three at launch.

## Credit
The clip handoff is adapted from [Obsidian Web Clipper](https://github.com/obsidianmd/obsidian-clipper) (MIT). See `NOTICE`. LYT Writer is not made by or affiliated with Obsidian.
