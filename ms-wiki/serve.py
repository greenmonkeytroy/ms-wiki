#!/usr/bin/env python3
"""
Obsidian LLM Wiki - browser interface
=====================================

A dependency-free, read-only web interface for an Obsidian vault.

    python serve.py /path/to/LLM-Wiki

Then open http://127.0.0.1:8420 (opens automatically).

Requires: Python 3.8+. No pip installs, no internet access needed.
The vault is never written to -- every file is opened read-only.
"""

from __future__ import annotations

import argparse
import base64
import hmac
import html
import json
import math
import mimetypes
import os
import posixpath
import re
import socketserver
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))

MD_EXT = {".md", ".markdown"}
# "raw" is deliberately excluded: it holds immutable source clippings (see CLAUDE.md's
# ingest workflow), not reader-facing content -- never shown in the tree, search, or graph.
# "raw for processing" is unsorted staging material for organize-naval-assets.py -- same
# reasoning: not vetted, not reader-facing, must not be servable via /asset either.
SKIP_DIRS = {".obsidian", ".trash", ".git", ".stfolder", ".stversions", "node_modules",
             "__pycache__", "raw", "raw for processing"}

# ---------------------------------------------------------------------------
# parsing helpers
# ---------------------------------------------------------------------------

FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.DOTALL)
# [[target#heading|alias]] and ![[embed]]
WIKILINK_RE = re.compile(r"(!?)\[\[([^\]\[|#^]*)((?:#|\^)[^\]\[|]*)?(?:\|([^\]\[]*))?\]\]")
MD_LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
TAG_RE = re.compile(r"(?:(?<=\s)|\A)#([A-Za-z0-9_][A-Za-z0-9_\-/]*)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$", re.MULTILINE)
CODE_FENCE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def parse_frontmatter(text: str):
    """Parse the small slice of YAML that Obsidian frontmatter actually uses."""
    m = FM_RE.match(text)
    if not m:
        return {}, text
    body = text[m.end():]
    data = {}
    key = None
    for raw in m.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.lstrip().startswith("- ") and key:
            data.setdefault(key, [])
            if isinstance(data[key], list):
                data[key].append(_scalar(raw.lstrip()[2:]))
            continue
        if ":" not in raw:
            continue
        key, _, val = raw.partition(":")
        key = key.strip()
        val = val.strip()
        if val == "":
            data[key] = []
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [_scalar(p) for p in inner.split(",") if p.strip()] if inner else []
        else:
            data[key] = _scalar(val)
    return data, body


def _scalar(v: str):
    v = v.strip().strip('"').strip("'").strip()
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return v


def strip_code(text: str) -> str:
    """Blank out code so links/tags inside code blocks are not indexed."""
    text = CODE_FENCE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    return INLINE_CODE_RE.sub("", text)


def norm(s: str) -> str:
    return s.strip().lower()


# ---------------------------------------------------------------------------
# lightweight lexical-semantic search
#
# No embeddings, no models, no internet -- but plain substring search misses
# morphological variants ("torpedoes" vs "torpedo") and can't surface a note
# that's clearly *about* your query without using its exact words. This adds:
#   - stemming, so word forms collapse together
#   - TF-IDF-style ranking, so rare/distinctive terms count more than common ones
#   - prefix matching on the last (currently-being-typed) word
#   - query expansion via corpus co-occurrence: terms that tend to appear in the
#     same notes as your query terms are pulled in as lower-weight "related"
#     matches, which is a cheap, dependency-free stand-in for real embeddings,
#     derived entirely from this vault's own content.
# ---------------------------------------------------------------------------

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "but", "by", "for", "from",
    "had", "has", "have", "he", "her", "hers", "him", "his", "i", "if", "in", "into",
    "is", "it", "its", "me", "my", "no", "nor", "not", "of", "on", "or", "our", "own",
    "she", "so", "than", "that", "the", "their", "them", "then", "there", "these",
    "they", "this", "those", "to", "too", "us", "was", "we", "were", "what", "when",
    "where", "which", "who", "whom", "why", "will", "with", "would", "you", "your",
    "also", "can", "could", "may", "might", "must", "shall", "should", "about",
    "above", "after", "again", "against", "all", "any", "because", "before", "below",
    "between", "both", "did", "do", "does", "doing", "down", "during", "each", "few",
    "further", "here", "how", "more", "most", "off", "once", "only", "other", "out",
    "over", "same", "some", "such", "through", "under", "until", "up", "very", "while",
}

TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*")

_STEM_RULES = sorted([
    ("ational", "ate"), ("ization", "ize"), ("iveness", "ive"), ("fulness", "ful"),
    ("ousness", "ous"), ("tional", "tion"), ("biliti", "ble"), ("shes", "sh"),
    ("ches", "ch"), ("sses", "ss"), ("edly", ""), ("ing", ""), ("ment", ""),
    ("ness", ""), ("able", ""), ("ible", ""), ("ies", "y"), ("ed", ""), ("es", ""),
    ("s", ""),
], key=lambda r: -len(r[0]))


def stem(word: str) -> str:
    """Light suffix-stripping stemmer. Not linguistically exact -- it only needs to
    be consistent between indexing and querying so variants land on the same
    bucket (torpedoes/torpedo, diving/dive, guns/gun)."""
    if len(word) <= 3:
        return word
    if word.endswith("ss"):
        return word  # don't let the bare "s" rule mangle class/glass/process/...
    for suf, rep in _STEM_RULES:
        if word.endswith(suf) and len(word) - len(suf) + len(rep) >= 3:
            return word[: -len(suf)] + rep
    return word


def normalize_token(tok: str) -> str:
    """Stem plain words; leave identifiers alone (anything with a digit, hyphen or
    apostrophe) so 'SS-172' or 'Mk-14' stay searchable as exact tokens."""
    if any(c.isdigit() for c in tok) or "-" in tok or "'" in tok:
        return tok
    return stem(tok)


def index_terms(text: str, surface: dict = None) -> dict:
    """Term -> weight for one document. A compound token like 'SS-172' is indexed
    whole (full weight) and by its parts (partial weight), so both an exact
    identifier search and a bare-number search can find it.

    If `surface` is given, it collects stem -> a real word that produced it, so the
    UI can display "conning" instead of the stem "conn"."""
    tf: dict = {}
    for tok in TOKEN_RE.findall(text.lower()):
        if len(tok) < 2:
            continue
        norm_t = normalize_token(tok)
        tf[norm_t] = tf.get(norm_t, 0) + 1
        if surface is not None and norm_t not in surface:
            surface[norm_t] = tok
        if "-" in tok or "'" in tok:
            for part in re.split(r"[-']", tok):
                if len(part) >= 2:
                    pn = normalize_token(part)
                    tf[pn] = tf.get(pn, 0) + 0.4
                    if surface is not None and pn not in surface:
                        surface[pn] = part
    return tf


# ---------------------------------------------------------------------------
# the index
# ---------------------------------------------------------------------------

class Note:
    __slots__ = ("path", "abspath", "name", "title", "fm", "tags", "content",
                 "links", "unresolved", "headings", "mtime", "size", "words",
                 "term_freq")

    def __init__(self, path, abspath):
        self.path = path            # vault-relative, posix separators, incl. .md
        self.abspath = abspath
        self.name = posixpath.splitext(posixpath.basename(path))[0]
        self.title = self.name
        self.fm = {}
        self.tags = []
        self.content = ""
        self.links = []             # resolved -> list of note paths
        self.unresolved = []        # link targets with no matching file
        self.headings = []
        self.mtime = 0.0
        self.size = 0
        self.words = 0
        self.term_freq = {}         # stemmed search term -> weight, this note


class Vault:
    def __init__(self, root: str):
        self.root = os.path.abspath(root)
        self.lock = threading.RLock()
        self.notes: dict[str, Note] = {}
        self.backlinks: dict[str, list[str]] = {}
        self.by_name: dict[str, list[str]] = {}
        self.by_stem_path: dict[str, str] = {}
        self.attachments: dict[str, str] = {}   # lowercase basename -> rel path
        self.tags: dict[str, list[str]] = {}
        self.postings: dict[str, set] = {}      # search term -> set of note paths
        self.df: dict[str, int] = {}            # search term -> document frequency
        self.surface: dict[str, str] = {}       # search term -> a real word that stems to it
        self.indexed_at = 0.0
        self.errors: list[str] = []

    # -- scanning ----------------------------------------------------------
    def _walk(self):
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
            for fn in sorted(filenames):
                if fn.startswith("."):
                    continue
                ap = os.path.join(dirpath, fn)
                rel = os.path.relpath(ap, self.root).replace(os.sep, "/")
                yield rel, ap

    def signature(self):
        """Cheap fingerprint used to detect vault changes."""
        sig = []
        for rel, ap in self._walk():
            try:
                st = os.stat(ap)
            except OSError:
                continue
            sig.append((rel, int(st.st_mtime), st.st_size))
        return hash(tuple(sig))

    def reindex(self):
        notes: dict[str, Note] = {}
        attachments: dict[str, str] = {}
        errors: list[str] = []
        surface: dict[str, str] = {}

        for rel, ap in self._walk():
            ext = posixpath.splitext(rel)[1].lower()
            if ext not in MD_EXT:
                attachments.setdefault(posixpath.basename(rel).lower(), rel)
                attachments.setdefault(rel.lower(), rel)
                continue
            try:
                with open(ap, "r", encoding="utf-8", errors="replace") as fh:
                    raw = fh.read()
                st = os.stat(ap)
            except OSError as exc:
                errors.append(f"{rel}: {exc}")
                continue

            n = Note(rel, ap)
            n.fm, body = parse_frontmatter(raw)
            n.content = body
            n.mtime = st.st_mtime
            n.size = st.st_size
            n.words = len(body.split())

            t = n.fm.get("title")
            if isinstance(t, str) and t.strip():
                n.title = t.strip()

            clean = strip_code(body)

            tags = set()
            for key in ("tags", "tag"):
                v = n.fm.get(key)
                if isinstance(v, str):
                    tags.update(p.strip().lstrip("#") for p in re.split(r"[,\s]+", v) if p.strip())
                elif isinstance(v, list):
                    tags.update(str(p).strip().lstrip("#") for p in v if str(p).strip())
            tags.update(TAG_RE.findall(clean))
            n.tags = sorted(t for t in tags if t)

            n.headings = [{"level": len(h[0]), "text": h[1]} for h in HEADING_RE.findall(clean)]
            search_text = n.title + " " + " ".join(h["text"] for h in n.headings) + " " + clean
            n.term_freq = index_terms(search_text, surface)
            notes[rel] = n

        # link resolution tables
        by_name: dict[str, list[str]] = {}
        by_stem_path: dict[str, str] = {}
        for rel in notes:
            stem = posixpath.splitext(rel)[0]
            by_stem_path[norm(stem)] = rel
            by_name.setdefault(norm(posixpath.basename(stem)), []).append(rel)
            alias = notes[rel].fm.get("aliases") or notes[rel].fm.get("alias")
            if isinstance(alias, str):
                alias = [alias]
            if isinstance(alias, list):
                for a in alias:
                    a = str(a).strip()
                    if a:
                        by_name.setdefault(norm(a), []).append(rel)

        backlinks: dict[str, list[str]] = {p: [] for p in notes}

        for rel, n in notes.items():
            clean = strip_code(n.content)
            targets, unresolved = [], []
            seen = set()

            def add(raw_target: str):
                raw_target = raw_target.strip()
                if not raw_target:
                    return
                hit = self._resolve(raw_target, rel, by_stem_path, by_name)
                if hit:
                    if hit not in seen and hit != rel:
                        seen.add(hit)
                        targets.append(hit)
                elif raw_target not in unresolved:
                    unresolved.append(raw_target)

            for bang, target, _anchor, _alias in WIKILINK_RE.findall(clean):
                ext = posixpath.splitext(target.strip())[1].lower()
                if bang and ext and ext not in MD_EXT:
                    continue  # ![[image.png]] and other attachment embeds
                add(target)
            for target in MD_LINK_RE.findall(clean):
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:", target) or target.startswith("#"):
                    continue
                add(urllib.parse.unquote(target))

            n.links = targets
            n.unresolved = unresolved
            for t in targets:
                backlinks[t].append(rel)

        tagmap: dict[str, list[str]] = {}
        for rel, n in notes.items():
            for t in n.tags:
                tagmap.setdefault(t, []).append(rel)

        df: dict[str, int] = {}
        postings: dict[str, set] = {}
        for rel, n in notes.items():
            for t in n.term_freq:
                df[t] = df.get(t, 0) + 1
                postings.setdefault(t, set()).add(rel)

        with self.lock:
            self.notes = notes
            self.backlinks = backlinks
            self.by_name = by_name
            self.by_stem_path = by_stem_path
            self.attachments = attachments
            self.tags = tagmap
            self.postings = postings
            self.df = df
            self.surface = surface
            self.errors = errors
            self.indexed_at = time.time()

    @staticmethod
    def _resolve(target, source_rel, by_stem_path, by_name):
        """Obsidian-ish link resolution: exact path, then shortest unique name."""
        t = target.replace("\\", "/").strip()
        if t.lower().endswith(".md"):
            t = t[:-3]
        t = t.rstrip("/")
        if not t:
            return None

        # relative to the linking note's folder
        src_dir = posixpath.dirname(source_rel)
        if src_dir and (t.startswith("./") or t.startswith("../")):
            cand = posixpath.normpath(posixpath.join(src_dir, t))
            if norm(cand) in by_stem_path:
                return by_stem_path[norm(cand)]
        if norm(t) in by_stem_path:
            return by_stem_path[norm(t)]
        if src_dir:
            cand = posixpath.normpath(posixpath.join(src_dir, t))
            if norm(cand) in by_stem_path:
                return by_stem_path[norm(cand)]
        base = norm(posixpath.basename(t))
        hits = by_name.get(base)
        if hits:
            if len(hits) > 1 and src_dir:
                same = [h for h in hits if posixpath.dirname(h) == src_dir]
                if same:
                    return same[0]
            return hits[0]
        return None

    # -- serialization -----------------------------------------------------
    def note_summary(self, n: Note):
        return {
            "path": n.path,
            "name": n.name,
            "title": n.title,
            "tags": n.tags,
            "mtime": n.mtime,
            "size": n.size,
            "words": n.words,
            "links": len(n.links),
            "backlinks": len(self.backlinks.get(n.path, [])),
        }

    def tree(self):
        with self.lock:
            notes = [self.note_summary(n) for n in self.notes.values()]
            tags = sorted(((t, len(v)) for t, v in self.tags.items()), key=lambda x: (-x[1], x[0].lower()))
            return {
                "vault": os.path.basename(self.root) or self.root,
                "root": self.root,
                "count": len(notes),
                "notes": sorted(notes, key=lambda n: n["path"].lower()),
                "tags": [{"tag": t, "count": c} for t, c in tags],
                "indexed_at": self.indexed_at,
                "errors": self.errors[:20],
            }

    def note(self, path: str):
        with self.lock:
            n = self.notes.get(path)
            if not n:
                # tolerate case differences / missing extension
                cand = self._resolve(path, "", self.by_stem_path, self.by_name)
                n = self.notes.get(cand) if cand else None
            if not n:
                return None
            back = []
            for src in sorted(set(self.backlinks.get(n.path, [])), key=str.lower):
                s = self.notes[src]
                back.append({
                    "path": s.path, "title": s.title,
                    "context": self._context(s, n),
                })
            out = [{"path": p, "title": self.notes[p].title} for p in n.links if p in self.notes]
            data = self.note_summary(n)
            data.update({
                "frontmatter": n.fm,
                "content": n.content,
                "headings": n.headings,
                "backlinksList": back,
                "outlinks": out,
                "unresolved": n.unresolved,
                "folder": posixpath.dirname(n.path),
            })
            return data

    def _context(self, source: Note, target: Note, width=220):
        """Find the sentence in `source` that mentions `target`."""
        needles = [target.name, posixpath.splitext(target.path)[0]]
        low = source.content
        for needle in needles:
            idx = low.lower().find("[[" + needle.lower())
            if idx == -1:
                idx = low.lower().find(needle.lower())
            if idx != -1:
                start = max(0, idx - width // 2)
                end = min(len(low), idx + width // 2)
                snippet = low[start:end].replace("\n", " ").strip()
                return ("..." if start else "") + snippet + ("..." if end < len(low) else "")
        return ""

    def search(self, query: str, limit=80):
        q = query.strip()
        if not q:
            return []
        raw_tokens = TOKEN_RE.findall(q.lower())
        if not raw_tokens:
            return []
        norm_tokens = [normalize_token(t) for t in raw_tokens]

        with self.lock:
            N = max(1, len(self.notes))

            def idf(t):
                return math.log((N + 1) / (len(self.postings.get(t, ())) + 1)) + 1

            # exact term matches...
            direct = {t for t in norm_tokens if t not in STOPWORDS and t in self.postings}
            # ...plus prefix matches on the last word, so results update while it's
            # still being typed ("torp" -> "torpedo" before the word is finished).
            last = norm_tokens[-1]
            if last and last not in STOPWORDS and len(last) >= 2:
                prefix_hits = [t for t in self.postings
                               if t != last and t not in STOPWORDS and t.startswith(last)]
                prefix_hits.sort(key=lambda t: (len(t), -len(self.postings[t])))
                direct.update(prefix_hits[:15])

            candidates = set()
            for t in direct:
                candidates |= self.postings[t]

            # corpus co-occurrence: terms that share documents with a query term are
            # treated as "related" and pulled in at a discount. This is the
            # dependency-free stand-in for embeddings -- it's derived entirely from
            # which terms tend to appear in the same notes across this vault.
            related_weight: dict = {}
            for t in direct:
                docs = self.postings[t]
                if not (0 < len(docs) <= 40):
                    continue  # too rare to expand from, or too common to be a useful signal
                co: dict = {}
                for d in docs:
                    for other in self.notes[d].term_freq:
                        if other == t or other in STOPWORDS or other in direct or other.isdigit():
                            continue
                        co[other] = co.get(other, 0) + 1
                ranked = sorted(co.items(), key=lambda kv: -(kv[1] / (self.df.get(kv[0], 1) ** 0.5)))
                for other, _ in ranked[:6]:
                    related_weight[other] = max(related_weight.get(other, 0.0), 0.35)

            for t in related_weight:
                candidates |= self.postings.get(t, set())

            if not candidates:
                return []

            results = []
            for path in candidates:
                n = self.notes[path]
                score = 0.0
                rel_hits = []
                for t in direct:
                    tf = n.term_freq.get(t)
                    if tf:
                        score += (1 + math.log(tf)) * idf(t)
                for t, w in related_weight.items():
                    tf = n.term_freq.get(t)
                    if tf:
                        score += (1 + math.log(tf)) * idf(t) * w
                        rel_hits.append(t)
                if score <= 0:
                    continue
                title_low = n.title.lower()
                if any(rt in title_low for rt in raw_tokens):
                    score += 6
                snippet, line = self._snippet(n.content, raw_tokens)
                display_related = sorted({self.surface.get(t, t) for t in rel_hits})[:5]
                results.append({
                    "path": path, "title": n.title, "score": round(score, 3),
                    "snippet": snippet, "line": line, "tags": n.tags,
                    "related": display_related,
                })
        results.sort(key=lambda r: (-r["score"], r["title"].lower()))
        return results[:limit]

    @staticmethod
    def _snippet(text: str, terms, width=260):
        low = text.lower()
        pos = -1
        for t in terms:
            p = low.find(t)
            if p != -1 and (pos == -1 or p < pos):
                pos = p
        if pos == -1:
            return text[:width].replace("\n", " ").strip(), 0
        line = text.count("\n", 0, pos) + 1
        start = max(0, pos - 90)
        end = min(len(text), pos + width - 90)
        s = text[start:end].replace("\n", " ").strip()
        return ("..." if start else "") + s + ("..." if end < len(text) else ""), line

    def graph(self):
        with self.lock:
            nodes, edges, seen = [], [], set()
            for rel, n in self.notes.items():
                nodes.append({
                    "id": rel, "title": n.title,
                    "folder": posixpath.dirname(rel),
                    "tags": n.tags,
                    "deg": len(n.links) + len(self.backlinks.get(rel, [])),
                })
                for t in n.links:
                    key = (rel, t)
                    if key not in seen:
                        seen.add(key)
                        edges.append({"source": rel, "target": t})
            return {"nodes": nodes, "links": edges}

    def resolve_asset(self, target: str):
        # target arrives already URL-decoded (via parse_qs in do_GET) -- do not unquote again.
        t = target.replace("\\", "/").strip().lstrip("/")
        with self.lock:
            hit = self.attachments.get(t.lower()) or self.attachments.get(posixpath.basename(t).lower())
        if not hit:
            return None
        ap = os.path.abspath(os.path.join(self.root, hit))
        if not ap.startswith(self.root):
            return None
        return ap if os.path.isfile(ap) else None


# ---------------------------------------------------------------------------
# http layer
# ---------------------------------------------------------------------------

class Handler(BaseHTTPRequestHandler):
    server_version = "ObsidianWiki/1.0"
    vault: Vault = None  # type: ignore
    auth_creds: dict = None  # type: ignore  -- {username: password}, set from --auth; None/empty means auth disabled

    def log_message(self, fmt, *args):
        if self.server.verbose:  # type: ignore[attr-defined]
            sys.stderr.write("  %s - %s\n" % (self.address_string(), fmt % args))

    # -- auth ----------------------------------------------------------------
    def _authorized(self) -> bool:
        """Constant-time HTTP Basic Auth check against every configured login. No-op
        (always True) unless --auth was passed -- this exists for exposing the server
        beyond localhost/LAN, where anyone with the URL would otherwise see the whole
        vault. Every login has full access; there are no per-user permissions."""
        if not self.auth_creds:
            return True
        header = self.headers.get("Authorization", "")
        if not header.startswith("Basic "):
            return False
        try:
            decoded = base64.b64decode(header[6:]).decode("utf-8", "replace")
            user, _, pw = decoded.partition(":")
        except Exception:
            return False
        # check against every configured user (not just a dict lookup by key) so
        # matching doesn't short-circuit in a way that could leak which usernames exist
        ok = False
        for u, p in self.auth_creds.items():
            if hmac.compare_digest(user, u) and hmac.compare_digest(pw, p):
                ok = True
        return ok

    def _require_auth(self):
        body = b"Authentication required."
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="ms-wiki", charset="UTF-8"')
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    # -- helpers -----------------------------------------------------------
    def _json(self, obj, code=200):
        payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def _file(self, path, ctype=None):
        try:
            with open(path, "rb") as fh:
                data = fh.read()
        except OSError:
            self._error(404, "Not found")
            return
        ctype = ctype or mimetypes.guess_type(path)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _error(self, code, msg):
        body = json.dumps({"error": msg}).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    # -- routes ------------------------------------------------------------
    def do_GET(self):
        if not self._authorized():
            return self._require_auth()

        parsed = urllib.parse.urlparse(self.path)
        route = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)
        one = lambda k, d="": (qs.get(k) or [d])[0]

        try:
            if route in ("/", "/index.html"):
                return self._file(os.path.join(HERE, "ui.html"), "text/html; charset=utf-8")

            if route == "/api/tree":
                return self._json(self.vault.tree())

            if route == "/api/note":
                data = self.vault.note(one("path"))
                return self._json(data) if data else self._error(404, "Note not found")

            if route == "/api/search":
                return self._json({"results": self.vault.search(one("q"))})

            if route == "/api/graph":
                return self._json(self.vault.graph())

            if route == "/api/reindex":
                self.vault.reindex()
                return self._json({"ok": True, "count": len(self.vault.notes)})

            if route == "/api/random":
                import random
                with self.vault.lock:
                    keys = list(self.vault.notes)
                return self._json({"path": random.choice(keys) if keys else None})

            if route == "/asset":
                ap = self.vault.resolve_asset(one("path"))
                return self._file(ap) if ap else self._error(404, "Asset not found")

            return self._error(404, "No such route")
        except BrokenPipeError:
            pass
        except Exception as exc:  # keep the server alive on any handler bug
            import traceback
            traceback.print_exc()
            try:
                self._error(500, str(exc))
            except Exception:
                pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
    verbose = False


def watcher(vault: Vault, interval: float):
    last = vault.signature()
    while True:
        time.sleep(interval)
        try:
            sig = vault.signature()
            if sig != last:
                last = sig
                vault.reindex()
                print(f"  vault changed -> reindexed ({len(vault.notes)} notes)")
        except Exception as exc:
            print(f"  watcher error: {exc}")


def main():
    ap = argparse.ArgumentParser(description="Browser interface for an Obsidian vault (read-only).")
    ap.add_argument("vault", nargs="?", default=".", help="path to the vault folder")
    ap.add_argument("-p", "--port", type=int, default=8420)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--no-browser", action="store_true", help="do not open a browser window")
    ap.add_argument("--no-watch", action="store_true", help="do not auto-reindex on file changes")
    ap.add_argument("--interval", type=float, default=4.0, help="seconds between change checks")
    ap.add_argument("--auth", metavar="USER:PASS", action="append",
                     help="require HTTP Basic Auth. Repeatable -- pass --auth once per login "
                          "to give multiple people their own credentials (everyone has equal, "
                          "full access; there's no per-user permission split). Or set the "
                          "MSWIKI_AUTH env var instead (';'-separated for multiple: "
                          "'user1:pass1;user2:pass2'), so passwords don't sit in shell history. "
                          "Strongly recommended any time this server is reachable from outside "
                          "localhost -- there is no other access control.")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    root = os.path.abspath(os.path.expanduser(args.vault))
    if not os.path.isdir(root):
        sys.exit(f"Not a folder: {root}")

    auth_entries = list(args.auth or [])
    if not auth_entries and os.environ.get("MSWIKI_AUTH"):
        auth_entries = os.environ["MSWIKI_AUTH"].split(";")

    creds = {}
    for entry in auth_entries:
        if ":" not in entry:
            sys.exit(f"--auth must be USER:PASS (got: {entry!r})")
        user, _, pw = entry.partition(":")
        if not user or not pw:
            sys.exit(f"--auth USER:PASS -- both parts required (got: {entry!r})")
        creds[user] = pw

    if creds:
        Handler.auth_creds = creds
    elif args.host != "127.0.0.1":
        print(f"  WARNING: --host {args.host} exposes this beyond localhost with no "
              f"authentication (--auth USER:PASS). Anyone who can reach it sees the whole vault.")

    vault = Vault(root)
    t0 = time.time()
    vault.reindex()
    print(f"Obsidian LLM Wiki")
    print(f"  vault   {root}")
    print(f"  indexed {len(vault.notes)} notes in {time.time() - t0:.2f}s")
    if vault.errors:
        print(f"  {len(vault.errors)} file(s) could not be read")

    if not args.no_watch:
        threading.Thread(target=watcher, args=(vault, args.interval), daemon=True).start()

    Handler.vault = vault
    port = args.port
    for attempt in range(20):
        try:
            httpd = Server((args.host, port), Handler)
            break
        except OSError:
            port += 1
    else:
        sys.exit("Could not bind a port")
    httpd.verbose = args.verbose

    url = f"http://{args.host}:{port}"
    if Handler.auth_creds:
        auth_note = f"   (auth: {', '.join(sorted(Handler.auth_creds))})"
    else:
        auth_note = "   (no auth)"
    print(f"  serving {url}{auth_note}   (ctrl-c to stop)")
    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nbye")


if __name__ == "__main__":
    main()
