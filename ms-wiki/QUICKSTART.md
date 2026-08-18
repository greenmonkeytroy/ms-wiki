# Quick Start

Browse this vault in a browser. No installs, no internet — just Python.

## 1. Run it

Open a terminal in this folder (`d:\_CLAUDE-LOCAL\ms-wiki\ms-wiki`) and run:

**PowerShell / cmd:**
```
py serve.py .
```

**Git Bash / WSL:**
```
python3 serve.py .
```

Your browser opens automatically at **http://127.0.0.1:8420**. If you don't want that, add `--no-browser` and open the link yourself.

## 2. Find things

| Action | How |
| --- | --- |
| Jump to any note | `Ctrl+K` (or the *Jump* button), type, `Enter` |
| Search | `/` to focus the search box, or click it. Ranked by relevance, not just literal matches — stemmed ("torpedoes" finds "torpedo") and expanded with related terms from the rest of the vault, shown as "also via: ..." under a result |
| Browse by folder | Left sidebar → **Files** tab |
| Browse by tag | Left sidebar → **Tags** tab, click a tag to filter the tree |
| Recently edited | Left sidebar → **Recent** tab |
| See how notes connect | `G` for graph view — drag to pan, scroll to zoom, click a node to open it |
| Random note | `R` |
| Light / dark theme | `T` |

## 3. Editing

Edit notes normally in Obsidian (or any text editor) — the browser view is read-only and auto-detects changes within a few seconds. Click the reindex icon (top right, circular-arrow button) to force an immediate refresh instead of waiting.

## 4. Stop it

`Ctrl+C` in the terminal running `serve.py`.

## On another device

This tool only searches whatever's on the machine you run it on. The vault itself
syncs across devices via Obsidian Sync, but this browser index doesn't follow it —
you'd need to run `serve.py` separately on each device. For search that's already
multi-device (built into Obsidian, no separate server), use the **Smart Connections**
plugin instead — it's real embeddings-based semantic search, not this tool's
lexical/TF-IDF search, and the two don't share an index.

## If something goes wrong

- **Port already in use** — it auto-picks the next free port (8421, 8422, ...) and prints whichever one it lands on; check the terminal output.
- **"Python was not found"** — on Windows, use `py` (the launcher), not `python`, unless you've installed Python from python.org.
- **Full options and how it works** — see [README.md](README.md).
