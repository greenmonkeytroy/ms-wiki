## ms-wiki quick start

**The vault**: `d:\_CLAUDE-LOCAL\ms-wiki\ms-wiki` — WWII naval reference wiki, synced via Obsidian Sync, with Smart Connections (embeddings search) installed in Obsidian.

**Two processes must be running for public/team access to work** — both are long-running foreground commands the user runs themselves in their own PowerShell windows (not managed by Claude's background Bash tool; launching `serve.py --auth` via Bash gets blocked by the permission classifier since it embeds a credential):

1. `serve.py` with both logins:
   ```powershell
   py "D:\_CLAUDE-LOCAL\ms-wiki\ms-wiki\serve.py" "D:\_CLAUDE-LOCAL\ms-wiki\ms-wiki" --no-browser --auth 'troy@monkeystack.com.au:<password>' --auth 'development@monkeystack.com.au:<password>'
   ```
2. `cloudflared tunnel run ms-wiki` — note `cloudflared.exe` is **not on PATH**, invoke as `& "$env:USERPROFILE\cloudflared.exe" tunnel run ms-wiki` or by full path `C:\Users\Monkeystack\cloudflared.exe`.

**Public URL**: `https://wiki.greenmonkeytroy.xyz` — Basic Auth, two logins: `troy@monkeystack.com.au` and `development@monkeystack.com.au` (passwords not stored in memory or here — ask the user if needed).

**The recurring gotcha — check this FIRST if anything behaves inconsistently after a restart**: `Ctrl+C` reliably fails to actually kill the previous `serve.py` process on this machine. Windows' looser `SO_REUSEADDR` semantics let multiple stale processes stay bound to port 8420 simultaneously, and requests land on whichever one the OS routes to — causing symptoms like "this login works sometimes and not other times" or stale content appearing after an edit. This has happened repeatedly. Before touching any code or config:
```powershell
Get-Process python,py -ErrorAction SilentlyContinue | Select-Object Id,StartTime
Get-NetTCPConnection -LocalPort 8420 -State Listen | Select-Object OwningProcess
```
If more than one `python`/`py` pair shows up, or the listening PID doesn't match the most recent restart: `Stop-Process -Force` every stale PID, confirm `Get-NetTCPConnection -LocalPort 8420` comes back empty, then start exactly one fresh instance. **This has happened three times in one session already — after every restart, re-run the `OwningProcess` check again before trusting any test result. A normal-looking startup banner does not mean the restart actually replaced the old process.**

Separately: if the public URL returns Cloudflare `530`, that means `cloudflared tunnel run` isn't running (check `Get-Process cloudflared`) — not an auth or origin problem.

**`raw/` and `raw for processing/` are deliberately invisible** to `serve.py`'s web tool everywhere (local and public) — both are intentional exclusions (immutable source clippings, and unsorted staging images for `organize-naval-assets.py`, respectively), not a bug. If a third non-reader-facing folder shows up in the vault root, it likely needs the same treatment (`SKIP_DIRS` in `serve.py`) — check with the user rather than assuming it's already covered.

**Full details, history, and every other open item**: read the project memory file directly — ask to see `project_ms-wiki-browser-tool.md` in this project's auto-memory, or just proceed normally, since it loads automatically when relevant. `wiki/log.md` inside the vault has the full content-change history.
