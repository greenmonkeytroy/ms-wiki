# LLM Wiki — browser interface

A read-only web front end for an Obsidian vault. No pip installs, no CDN, no internet
required. Python 3.8+ and a browser is the whole dependency list.

## Run it

```bash
python serve.py "/path/to/LLM Wiki"
```

A browser opens at `http://127.0.0.1:8420`. Ctrl-C to stop.

Windows: `py serve.py "C:\Users\Monkeystack\Documents\LLM Wiki"`

Options:

| flag | meaning |
| --- | --- |
| `-p 9000` | pick a port (auto-increments if busy) |
| `--host 0.0.0.0` | expose on the LAN (default is localhost only) |
| `--no-browser` | don't auto-open a window |
| `--no-watch` | don't rescan for file changes |
| `--interval 10` | seconds between change checks (default 4) |
| `--auth USER:PASS` | require HTTP Basic Auth (or set env var `MSWIKI_AUTH` instead) |

The vault is opened read-only — nothing is ever written back to it.

**Security**: there is no access control unless you pass `--auth`. That's fine bound to
`127.0.0.1` (the default) since only this machine can reach it. The moment it's reachable
from anywhere else — `--host 0.0.0.0`, a LAN, a tunnel, a public URL — **always pass
`--auth USER:PASS`** (or `MSWIKI_AUTH`), since otherwise anyone who gets the link sees the
whole vault. `serve.py` is also built on Python's basic `http.server`, which isn't hardened
for public-internet exposure on its own; putting a TLS-terminating tunnel (e.g. Cloudflare
Tunnel) in front of it, rather than exposing it directly, is strongly recommended.

This tool is localhost-only, tied to whichever single machine runs it. If the vault
syncs to other devices (e.g. via Obsidian Sync), this search doesn't follow it there —
for semantic search that works across every synced device, see the **Smart Connections**
Obsidian plugin instead (real local-model embeddings, runs inside Obsidian itself).
The two are complementary, not redundant: this tool's search is lexical/TF-IDF and
needs nothing installed; Smart Connections' is embeddings-based and needs the plugin.

## What's in the UI

- **File tree** with folders, collapsible, note counts
- **Search** — stemmed and ranked (TF-IDF-style), so "torpedoes" finds "torpedo" and
  distinctive terms outrank common ones. Also expands each query with terms that
  co-occur with it across the vault, so a search can surface notes that are clearly
  related even without your exact words ("also via: ..." on a result) — a
  dependency-free, corpus-derived stand-in for real semantic embeddings. Results
  update as you type, with highlighted snippets and line numbers (`/` to focus)
- **Tag browser** — click any tag to filter the tree; click again to clear
- **Recent** — notes by modification time
- **Wikilinks** — `[[note]]`, `[[note|alias]]`, `[[note#heading]]`, `[[folder/note]]`,
  relative links and markdown links all resolve the way Obsidian resolves them.
  Broken links render in red and are listed in the sidebar as *Unresolved*.
- **Backlinks panel** with the surrounding sentence from each linking note
- **Outline** of headings, click to jump
- **Graph view** — force-directed, scoped to the whole vault or 1–2 hops around the
  current note. Drag to pan, scroll to zoom, drag a node to pin it, double-click to
  unpin, click to open.
- **Quick switcher** — ⌘K / Ctrl-K, fuzzy jump to any note
- Frontmatter table, callouts (`> [!tip]`), tables, task lists, code blocks with
  language labels, image embeds (`![[diagram.png]]`), dark/light themes

### Keyboard

| key | action |
| --- | --- |
| `⌘K` / `Ctrl-K` | quick switcher |
| `/` | focus search |
| `G` | graph view |
| `T` | toggle theme |
| `R` | random note |
| `Esc` | close overlay |

## How it works

`serve.py` walks the vault once at startup, parses frontmatter, tags, headings and
links (ignoring anything inside code blocks), and builds forward-link, backlink and
tag indexes in memory. A background thread compares a cheap mtime+size fingerprint
every few seconds and reindexes when the vault changes, so edits made in Obsidian show
up on refresh. `.obsidian`, `.trash`, `.git` and other dot-folders are skipped.

`ui.html` is a single-page app — file tree, search, markdown renderer, and a canvas
force simulation for the graph. It talks to these endpoints:

| endpoint | returns |
| --- | --- |
| `/api/tree` | all notes with titles, tags, mtimes, link counts + the tag list |
| `/api/note?path=` | content, frontmatter, headings, backlinks with context, outlinks, unresolved links |
| `/api/search?q=` | ranked results with snippets |
| `/api/graph` | `{nodes, links}` for the graph |
| `/api/reindex` | force a rescan |
| `/asset?path=` | images and other attachments |

Tested up to 600 notes with sub-10ms API responses. The graph simulation is O(n²) per
tick with a distance cutoff, so it stays smooth to roughly a thousand notes; past that,
use the 1-hop or 2-hop local scope.

## Extending it

Obvious next steps if you want them: editing and save-back, an LLM chat panel that
retrieves from the vault, Dataview-style queries, or exporting the whole thing as a
static site.
