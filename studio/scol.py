"""The link between the console and the Scol app (github.com/Amaljith75/scol).

* sync():     brings the console up to date with Scol: the app's own lesson checker
              (tools/build_content.py) and every published lesson, so new lessons are written,
              checked and numbered against what children already have.
* get_phone(): downloads the Scol app for the browser (scol-web.zip from Scol's latest release),
              so the phone preview is the real app, exactly as children see it.
* preview_bundle(pid): the lessons of one textbook (approved or not) built into the app's lesson
              bundle, for the phone preview.
* publish(pid): sends the approved chapters of a textbook into Scol's content/ folder on GitHub,
              in one commit. Scol then checks them, builds the lesson bundle and sends it to phones.
"""
import base64
import importlib
import io
import json
import shutil
import tempfile
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

import convert as cv

REPO = "Amaljith75/scol"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/"
API = f"https://api.github.com/repos/{REPO}"
WEB_ZIP = f"https://github.com/{REPO}/releases/latest/download/scol-web.zip"

SETTINGS = lambda: cv.DATA / "settings.json"  # noqa: E731  (cv.DATA can change in tests)
PHONE = lambda: cv.DATA / "phone"  # noqa: E731
STATE = lambda: cv.DATA / "scol.json"  # noqa: E731


class ScolError(ValueError):
    pass


# ---------- settings ----------

def settings():
    try:
        return json.loads(SETTINGS().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_settings(new):
    s = settings()
    tok = str(new.get("github_token", "")).strip()
    if tok and not tok.startswith("•"):
        s["github_token"] = tok
    if new.get("github_token") == "":
        s.pop("github_token", None)
    SETTINGS().parent.mkdir(parents=True, exist_ok=True)
    SETTINGS().write_text(json.dumps(s, indent=1), encoding="utf-8")
    return public_settings()


def public_settings():
    t = settings().get("github_token", "")
    return {"github_token": ("•••" + t[-4:]) if t else "", "repo": REPO}


def _state():
    try:
        return json.loads(STATE().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _set_state(**kv):
    s = {**_state(), **kv}
    STATE().parent.mkdir(parents=True, exist_ok=True)
    STATE().write_text(json.dumps(s, indent=1), encoding="utf-8")
    return s


def status():
    s = _state()
    phone = PHONE() / "index.html"
    return {
        "repo": REPO,
        "synced": s.get("synced", 0),
        "synced_files": s.get("synced_files", 0),
        "scol_commit": s.get("scol_commit", ""),
        "phone": phone.is_file(),
        "phone_at": s.get("phone_at", 0),
        "github": bool(settings().get("github_token")),
        "last_publish": s.get("last_publish"),
    }


# ---------- talking to GitHub ----------

def _req(url, data=None, method=None, token=None, accept="application/vnd.github+json", timeout=60):
    headers = {"User-Agent": "scol-console", "Accept": accept}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    body = None
    if data is not None:
        body = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, method=method or ("POST" if data is not None else "GET"), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        if e.code == 401:
            raise ScolError("GitHub refused the token (401). Check it on the Scol page.") from e
        if e.code == 403 and "rate limit" in detail.lower():
            raise ScolError("GitHub's limit for requests without a token was reached. Add a GitHub token on the Scol page.") from e
        if e.code in (403, 404) and token:
            raise ScolError(f"GitHub said {e.code}: the token needs 'Contents: read and write' on {REPO}.") from e
        raise ScolError(f"GitHub said {e.code}: {detail}") from e
    except urllib.error.URLError as e:
        raise ScolError(f"Could not reach GitHub ({e.reason}). Check the internet.") from e


def _api_json(path, data=None, method=None, token=None):
    return json.loads(_req(API + path, data=data, method=method, token=token) or b"{}")


# ---------- sync ----------

KEEP_LOCAL = ("_inbox/",)  # the console's own notes, never replaced


def sync():
    """Copies Scol's lesson checker and every published lesson (text files; pictures stay on GitHub) into
    this console, replacing what was here, so lessons are written and checked against the real app."""
    token = settings().get("github_token")
    ref = _api_json(f"/commits/{BRANCH}", token=token)
    sha = ref["sha"]
    tree = _api_json(f"/git/trees/{sha}?recursive=1", token=token)
    wanted = [t["path"] for t in tree.get("tree", []) if t["type"] == "blob" and (
        t["path"] == "tools/build_content.py"
        or (t["path"].startswith("content/") and t["path"].endswith((".md", ".json"))))]
    if "tools/build_content.py" not in wanted:
        raise ScolError("Scol's lesson checker was not found. Is the repository right?")
    staged = Path(tempfile.mkdtemp(prefix="scol-sync-"))
    try:
        for path in wanted:
            data = _req(f"https://raw.githubusercontent.com/{REPO}/{sha}/{path}", accept="*/*")
            out = staged / path
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
        # Only now replace: a sync cut off halfway never leaves the console half old, half new.
        content = cv.ROOT / "content"
        for f in content.rglob("*") if content.exists() else []:
            rel = f.relative_to(content).as_posix()
            if f.is_file() and f.suffix in (".md", ".json") and not rel.startswith(KEEP_LOCAL) \
                    and not (staged / "content" / rel).exists():
                f.unlink()  # gone from Scol
        for path in wanted:
            dest = cv.ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(staged / path, dest)
    finally:
        shutil.rmtree(staged, ignore_errors=True)
    importlib.reload(cv.bc)  # use the checker just downloaded
    _set_state(synced=int(time.time()), synced_files=len(wanted), scol_commit=sha[:7])
    return status()


def get_phone():
    """Downloads the Scol app for the browser from Scol's latest release."""
    data = _req(WEB_ZIP, accept="application/octet-stream", timeout=300)
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile as e:
        raise ScolError("The download was not the app. Has Scol published a build with scol-web.zip yet?") from e
    if "index.html" not in zf.namelist():
        raise ScolError("scol-web.zip has no index.html.")
    tmp = PHONE().with_name("phone.new")
    shutil.rmtree(tmp, ignore_errors=True)
    for name in zf.namelist():  # only plain paths inside the folder
        p = Path(name)
        if p.is_absolute() or ".." in p.parts:
            raise ScolError(f"unsafe path in scol-web.zip: {name}")
    zf.extractall(tmp)
    shutil.rmtree(PHONE(), ignore_errors=True)
    tmp.rename(PHONE())
    _set_state(phone_at=int(time.time()))
    return status()


def phone_file(rel):
    """A file of the downloaded app, or None."""
    base = PHONE().resolve()
    f = (base / (rel or "index.html")).resolve()
    if f.is_dir():
        f = f / "index.html"
    return f if (base == f or base in f.parents) and f.is_file() else None


# ---------- preview and publish ----------

def _rel(meta):
    return Path(meta["board"]) / f"class-{meta['class']}" / meta["subject"]


def _tree_with(pid, only_approved):
    """A copy of Scol's content/ with this textbook's chapters added at the place they will go."""
    meta = cv.load(pid)
    rel = _rel(meta)
    # <tmp>/content/..., so Scol's checker names everything (pictures too) as it does in Scol: content/...
    root = Path(tempfile.mkdtemp(prefix="scol-preview-")) / "content"
    content = cv.ROOT / "content"
    if content.exists():
        shutil.copytree(content, root, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("images", "_inbox"))
    if not (root / meta["board"] / "board.json").exists():
        (root / meta["board"]).mkdir(parents=True, exist_ok=True)
        (root / meta["board"] / "board.json").write_text(json.dumps({"name": {"en": meta["board"]}}), encoding="utf-8")
    if not (root / rel / "subject.json").exists():
        (root / rel).mkdir(parents=True, exist_ok=True)
        (root / rel / "subject.json").write_text(json.dumps({"name": {"en": meta["subject"].title()}}), encoding="utf-8")
    added, waiting = [], []
    for ch in cv.chapters(pid):
        pending = [n for n in ch["lessons"] if meta["review"].get(f"{ch['id']}/{n}") != "approved"]
        if not ch["lessons"] or (only_approved and pending):
            waiting.append(f"{ch['id']}: {len(pending)} lesson(s) not approved" if ch["lessons"] else f"{ch['id']}: no lessons")
            continue
        dest = root / rel / ch["id"]
        shutil.rmtree(dest, ignore_errors=True)
        shutil.copytree(cv.chapter_dir(pid, ch["id"]), dest)
        added.append(ch["id"])
    return meta, root, added, waiting


def _build(root):
    """Builds a content/ folder with Scol's own builder, as if it were Scol's content/ folder."""
    with cv._check_lock:
        cv.bc.errors.clear()
        real = cv.bc.CONTENT, cv.bc.ROOT
        cv.bc.CONTENT, cv.bc.ROOT = root, root.parent
        try:
            bundle = cv.bc.build()
        finally:
            cv.bc.CONTENT, cv.bc.ROOT = real
        problems = list(cv.bc.errors)
        cv.bc.errors.clear()
    return bundle, problems


def preview_bundle(pid):
    """Every lesson of this textbook (approved or not) with Scol's published lessons, as the app's bundle."""
    meta, root, added, _ = _tree_with(pid, only_approved=False)
    try:
        bundle, problems = _build(root)
    finally:
        shutil.rmtree(root.parent, ignore_errors=True)
    bundle["preview_problems"] = problems[:50]
    return bundle


def lesson_id(pid, cid, name):
    meta = cv.load(pid)
    return f"{_rel(meta).as_posix()}/{cid}/{Path(name).stem}"


def publish(pid):
    """Sends this textbook's fully approved chapters into Scol (content/), as one commit on main."""
    token = settings().get("github_token")
    if not token:
        raise ScolError("Add a GitHub token on the Scol page first (it needs 'Contents: read and write' on Amaljith75/scol).")
    meta, root, added, waiting = _tree_with(pid, only_approved=True)
    try:
        if not added:
            raise ScolError("No chapter is fully approved yet. Approve every lesson of a chapter, then publish.")
        bundle, problems = _build(root)
        if problems:
            raise ScolError("Scol's checker found problems, so nothing was sent: " + "; ".join(problems[:5]))
        rel = _rel(meta)
        files = {}
        for f in [root / meta["board"] / "board.json", root / rel / "subject.json"]:
            files[f"content/{f.relative_to(root).as_posix()}"] = f.read_bytes()
        for cid in added:
            for f in sorted((root / rel / cid).rglob("*")):
                if f.is_file():
                    files[f"content/{f.relative_to(root).as_posix()}"] = f.read_bytes()
        # pictures live with the project, not in the preview tree (it skips images)
        for cid in added:
            src = cv.chapter_dir(pid, cid) / "images"
            for f in sorted(src.glob("*")) if src.exists() else []:
                if f.is_file():
                    files[f"content/{rel.as_posix()}/{cid}/images/{f.name}"] = f.read_bytes()
    finally:
        shutil.rmtree(root.parent, ignore_errors=True)

    head = _api_json(f"/git/ref/heads/{BRANCH}", token=token)["object"]["sha"]
    base_tree = _api_json(f"/git/commits/{head}", token=token)["tree"]["sha"]
    entries = []
    for path, data in files.items():
        blob = _api_json("/git/blobs", {"content": base64.b64encode(data).decode(), "encoding": "base64"}, token=token)
        entries.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    tree = _api_json("/git/trees", {"base_tree": base_tree, "tree": entries}, token=token)
    if tree["sha"] == base_tree:
        result = {"published": added, "waiting": waiting, "commit": "", "url": "", "unchanged": True}
        _set_state(last_publish={**result, "at": int(time.time()), "project": pid})
        return result
    title = meta.get("title") or pid
    msg = (f"Lessons from Scol Console: {title} ({', '.join(added)})\n\n"
           f"{len(files)} files, checked by Scol's own lesson checker and approved in the console.")
    commit = _api_json("/git/commits", {"message": msg, "tree": tree["sha"], "parents": [head]}, token=token)
    _api_json(f"/git/refs/heads/{BRANCH}", {"sha": commit["sha"], "force": False}, method="PATCH", token=token)
    result = {"published": added, "waiting": waiting, "commit": commit["sha"][:7],
              "url": f"https://github.com/{REPO}/commit/{commit['sha']}", "files": len(files),
              "version": bundle.get("version")}
    _set_state(last_publish={**result, "at": int(time.time()), "project": pid})
    return result
