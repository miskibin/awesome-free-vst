#!/usr/bin/env python3
"""awesome-free-vst catalog tool. Standard library only.

    python scripts/catalog.py validate            # check every plugins/*.json
    python scripts/catalog.py pin <id> [<id>...]  # download, fill sha256 / size / bundles
    python scripts/catalog.py check <id> --checker PATH [--platform windows-x64]
                                                  # run synkopa-plugin-check, write results/ + screenshots/
    python scripts/catalog.py stars               # stars.json: GitHub stars of each `source` repository
    python scripts/catalog.py build               # catalog.json + the README table
    python scripts/catalog.py changed <base-ref>  # ids whose manifest changed since base-ref
    python scripts/catalog.py summary <platform>  # Markdown table of the results (CI job summary)
    python scripts/catalog.py submission EVENT OUT  # "Submit a plugin" issue -> plugins/<id>.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
RESULTS = ROOT / "results"
SHOTS = ROOT / "screenshots"
STARS = ROOT / "stars.json"
RAW = "https://raw.githubusercontent.com/miskibin/awesome-free-vst/main"

PLATFORMS = ["windows-x64", "linux-x64", "macos-universal", "macos-arm64", "macos-x64"]
ARCHIVES = {"zip", "tar.gz", "tar.xz"}
KINDS = {"instrument", "effect", "bundle"}
CATEGORIES = {
    "synth", "sampler", "drums", "modular", "reverb", "delay", "eq", "dynamics", "distortion",
    "modulation", "filter", "amp-sim", "pitch", "utility", "analyzer", "creative", "suite",
}
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA = re.compile(r"^[0-9a-f]{64}$")
# SPDX ids we accept as open source; extend when a new one shows up
OSS = {
    "GPL-2.0-only", "GPL-2.0-or-later", "GPL-3.0-only", "GPL-3.0-or-later", "LGPL-2.1-or-later",
    "LGPL-3.0-only", "LGPL-3.0-or-later", "AGPL-3.0-only", "AGPL-3.0-or-later", "MIT", "BSD-2-Clause",
    "BSD-3-Clause", "ISC", "Apache-2.0", "MPL-2.0", "Zlib", "Unlicense", "0BSD",
    # deprecated SPDX ids: use them when a project does not say "only" or "or later"
    "GPL-2.0", "GPL-3.0", "LGPL-3.0", "AGPL-3.0",
}
MAX_DOWNLOAD = 1_500_000_000
UA = "awesome-free-vst-catalog/1"


def host_platform() -> str:
    if sys.platform.startswith("win"):
        return "windows-x64"
    if sys.platform == "darwin":
        return "macos-universal"
    return "linux-x64"


def load(pid: str) -> dict:
    return json.loads((PLUGINS / f"{pid}.json").read_text(encoding="utf-8"))


def all_ids() -> list[str]:
    return sorted(p.stem for p in PLUGINS.glob("*.json"))


def save(pid: str, data: dict) -> None:
    (PLUGINS / f"{pid}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- validate

def problems(pid: str, d: dict) -> list[str]:
    out = []
    need = ["id", "name", "developer", "description", "kind", "category", "tags", "license", "homepage", "version", "released", "downloads"]
    allowed = set(need) | {"$schema", "source", "donate", "class", "notes"}
    for k in need:
        if k not in d:
            out.append(f"missing `{k}`")
    for k in d:
        if k not in allowed:
            out.append(f"unknown field `{k}`")
    if d.get("id") != pid:
        out.append(f"`id` must equal the file name ({pid})")
    if not SLUG.match(pid):
        out.append("the id must be kebab-case")
    if not (20 <= len(d.get("description", "")) <= 200):
        out.append("`description`: one sentence, 20-200 characters")
    if d.get("kind") not in KINDS:
        out.append(f"`kind` must be one of {sorted(KINDS)}")
    if d.get("category") not in CATEGORIES:
        out.append(f"`category` must be one of {sorted(CATEGORIES)}")
    tags = d.get("tags", [])
    if not tags or len(tags) > 8 or len(set(tags)) != len(tags) or not all(isinstance(t, str) and SLUG.match(t) for t in tags):
        out.append("`tags`: 1-8 unique kebab-case words")
    lic = d.get("license", "")
    if lic != "freeware" and lic not in OSS:
        out.append(f"`license` must be an SPDX id from the accepted list or `freeware` (got {lic!r})")
    if lic in OSS and not d.get("source"):
        out.append("an open-source plugin needs `source` (its repository)")
    for k in ("homepage", "source", "donate"):
        if k in d and not str(d[k]).startswith("https://"):
            out.append(f"`{k}` must be an https URL")
    if not DATE.match(d.get("released", "")):
        out.append("`released` must be YYYY-MM-DD")
    if re.search(r"nightly|latest|dev|snapshot", d.get("version", ""), re.I):
        out.append("`version` must be a stable release")
    dls = d.get("downloads", {})
    if not dls:
        out.append("`downloads` needs at least one platform")
    for plat, dl in dls.items():
        if plat not in PLATFORMS:
            out.append(f"unknown platform `{plat}`")
            continue
        t = dl.get("type")
        if t not in ARCHIVES | {"installer", "page"}:
            out.append(f"{plat}: unknown `type` {t!r}")
        if not str(dl.get("url", "")).startswith("https://"):
            out.append(f"{plat}: `url` must be https")
        for k in dl:
            if k not in {"type", "url", "sha256", "size", "bundles"}:
                out.append(f"{plat}: unknown field `{k}`")
        if t in ARCHIVES:
            if not SHA.match(dl.get("sha256", "")):
                out.append(f"{plat}: archives need `sha256` (run `catalog.py pin {pid}`)")
            if not isinstance(dl.get("size"), int) or dl["size"] <= 0:
                out.append(f"{plat}: archives need `size`")
            b = dl.get("bundles")
            if not b or not all(isinstance(x, str) and x.endswith(".vst3") and ".." not in x and not x.startswith("/") for x in b):
                out.append(f"{plat}: archives need `bundles` (relative .vst3 paths)")
    return out


def cmd_validate(_args) -> int:
    bad = 0
    names = {}
    for pid in all_ids():
        try:
            d = load(pid)
        except json.JSONDecodeError as e:
            print(f"plugins/{pid}.json: invalid JSON: {e}")
            bad += 1
            continue
        for p in problems(pid, d):
            print(f"plugins/{pid}.json: {p}")
            bad += 1
        key = d.get("name", "").lower()
        if key in names:
            print(f"plugins/{pid}.json: duplicate of plugins/{names[key]}.json")
            bad += 1
        names[key] = pid
    print(f"{len(all_ids())} plugins, {bad} problem(s)")
    return 1 if bad else 0


# ---------------------------------------------------------------- download / unpack

def download(url: str, dest: Path, expect_size: int | None = None) -> tuple[str, int]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    h = hashlib.sha256()
    n = 0
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        while chunk := r.read(1 << 20):
            n += len(chunk)
            if n > MAX_DOWNLOAD or (expect_size and n > expect_size):
                raise RuntimeError(f"download larger than expected ({n} bytes)")
            h.update(chunk)
            f.write(chunk)
    return h.hexdigest(), n


def safe_target(root: Path, name: str) -> Path:
    target = (root / name).resolve()
    if not str(target).startswith(str(root.resolve())):
        raise RuntimeError(f"archive entry escapes the folder: {name}")
    return target


def unpack(archive: Path, kind: str, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    if kind == "zip":
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                safe_target(dest, info.filename)
            z.extractall(dest)
    else:
        with tarfile.open(archive, "r:gz" if kind == "tar.gz" else "r:xz") as t:
            for m in t.getmembers():
                safe_target(dest, m.name)
                if m.issym() or m.islnk():
                    safe_target(dest, str(Path(m.name).parent / m.linkname))
            t.extractall(dest, filter="data") if sys.version_info >= (3, 12) else t.extractall(dest)


def find_bundles(root: Path) -> list[str]:
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        for n in list(dirnames) + filenames:
            if n.lower().endswith(".vst3"):
                out.append(Path(dirpath, n).relative_to(root).as_posix())
        dirnames[:] = [n for n in dirnames if not n.lower().endswith(".vst3")]
    return sorted(set(out))


def pin_one(pid: str, d: dict) -> list[str]:
    """Downloads each archive of `d`, fills sha256 / size / bundles. Returns what went wrong."""
    out = []
    for plat, dl in d["downloads"].items():
        if dl["type"] not in ARCHIVES:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "archive"
            print(f"{pid} {plat}: downloading {dl['url']}")
            try:
                sha, size = download(dl["url"], a)
                unpack(a, dl["type"], Path(tmp) / "x")
            except Exception as e:  # noqa: BLE001 - reported to whoever listed it
                out.append(f"{plat}: the download could not be read ({e})")
                continue
            bundles = find_bundles(Path(tmp) / "x")
            if not bundles:
                out.append(f"{plat}: the archive has no .vst3 bundle inside, so it cannot be installed in one click")
                continue
            dl.update(sha256=sha, size=size, bundles=dl.get("bundles") or bundles)
            print(f"  {size} bytes, sha256 {sha[:12]}..., bundles {bundles}")
    return out


def cmd_pin(args) -> int:
    for pid in args.ids:
        d = load(pid)
        if bad := pin_one(pid, d):
            print("\n".join(bad))
            return 1
        save(pid, d)
    return 0


# ---------------------------------------------------------------- submission (issue form)

# the labels of .github/ISSUE_TEMPLATE/submit-plugin.yml, as GitHub renders them in the issue body
FORM = {
    "Plugin name": "name", "Website": "homepage", "Windows x64 download": "windows-x64",
    "Linux x64 download": "linux-x64", "Category": "category", "Description": "description",
    "Notes": "notes", "Checklist": "checklist",
}
# what the bot works out itself, and the line that overrides it in Notes ("License: MIT")
INFERRED = {"developer": "Developer", "license": "License", "version": "Version", "released": "Released",
            "source": "Source", "tags": "Tags", "kind": "Kind"}
INSTRUMENT_CATEGORIES = {"synth", "sampler", "drums", "modular"}
# repository topics that say nothing about the sound
GENERIC_TOPICS = {"vst", "vst3", "vst2", "au", "aax", "lv2", "clap", "juce", "dpf", "plugin", "plugins", "audio",
                  "audio-plugin", "audio-plugins", "vst-plugin", "vst3-plugin", "music", "daw", "dsp", "cpp", "c-plus-plus",
                  "open-source", "free", "audio-effect", "audio-effects", "audio-unit", "vst-plugins", "vst3-plugins", "linux", "windows", "macos", "cross-platform", "iplug2", "cmake"}
GH_REPO = re.compile(r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")
GH_TAG = re.compile(r"/releases/download/([^/]+)/")


def github_api(path: str) -> dict | None:
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/{path}", headers=headers), timeout=30) as r:
            return json.load(r)
    except Exception as e:  # noqa: BLE001 - whatever is missing is asked for in the reply
        print(f"github {path}: {e}")
        return None


def from_github(urls: list[str]) -> dict:
    """Developer, source, license, version, release date and tags from the plugin's GitHub
    repository, when the website or a download link is on GitHub."""
    repo = next(((m[1], re.sub(r"\.git$", "", m[2])) for u in urls if (m := GH_REPO.match(u or ""))), None)
    if not repo:
        return {}
    r = github_api(f"repos/{repo[0]}/{repo[1]}")
    if not r:
        return {}
    out = {"source": r["html_url"]}
    owner = github_api(f"users/{r['owner']['login']}") or {}
    out["developer"] = owner.get("name") or r["owner"]["login"]
    lic = (r.get("license") or {}).get("spdx_id")
    if lic and lic != "NOASSERTION":
        out["license"] = lic
    tags = [t for t in r.get("topics", []) if t not in GENERIC_TOPICS and SLUG.match(t)]
    if tags:
        out["tags"] = tags[:8]
    tag = next((m[1] for u in urls if (m := GH_TAG.search(u or ""))), None)
    rel = github_api(f"repos/{r['full_name']}/releases/tags/{tag}" if tag else f"repos/{r['full_name']}/releases/latest")
    if rel and not rel.get("prerelease"):
        out["version"] = re.sub(r"^(?:v|version-|release-)", "", rel["tag_name"], flags=re.I)
        out["released"] = (rel.get("published_at") or "")[:10]
    return out
INSTALLERS = (".exe", ".msi", ".deb", ".rpm", ".pkg", ".dmg", ".appimage")


def form_fields(body: str) -> dict[str, str]:
    out, key = {}, None
    for line in (body or "").replace("\r\n", "\n").split("\n"):
        if line.startswith("### "):
            key = FORM.get(line[4:].strip())
            if key:
                out[key] = ""
        elif key:
            out[key] += line + "\n"
    return {k: ("" if v.strip() == "_No response_" else v.strip()) for k, v in out.items()}


def download_type(url: str) -> str:
    path = urllib.parse.urlparse(url).path.lower()
    if path.endswith(".zip"):
        return "zip"
    if path.endswith((".tar.gz", ".tgz")):
        return "tar.gz"
    if path.endswith(".tar.xz"):
        return "tar.xz"
    return "installer" if path.endswith(INSTALLERS) else "page"


def slug(name: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", name.lower())).strip("-")


def manifest_from_form(f: dict[str, str]) -> tuple[str, dict, list[str]]:
    """The plugin file a submission describes, and what is missing or wrong in it."""
    problems = []
    pid = slug(f.get("name", ""))
    d = {"$schema": "../schema/plugin.schema.json", "id": pid}
    for k in ("name", "description", "category", "homepage"):
        if f.get(k):
            d[k] = re.sub(r"\s+", " ", f[k])
    d["downloads"] = {}
    for plat in ("windows-x64", "linux-x64"):
        if url := f.get(plat, "").strip():
            d["downloads"][plat] = {"type": download_type(url), "url": url}
    # the rest comes from GitHub; "Key: value" lines in Notes override it, other lines are the notes
    d.update(from_github([f.get("homepage", "")] + [x["url"] for x in d["downloads"].values()]))
    keep = []
    for line in f.get("notes", "").split("\n"):
        k, _, v = line.partition(":")
        key = next((x for x, label in INFERRED.items() if label.lower() == k.strip().lower()), None)
        if key and v.strip():
            d[key] = v.strip()
        else:
            keep.append(line)
    if notes := "\n".join(keep).strip():
        d["notes"] = notes
    if isinstance(d.get("tags"), str):
        d["tags"] = [t for t in (slug(x) for x in d["tags"].split(",")) if t][:8]
    d.setdefault("tags", [d["category"]] if d.get("category") else [])
    d.setdefault("kind", "instrument" if d.get("category") in INSTRUMENT_CATEGORIES else "bundle" if d.get("category") == "suite" else "effect")
    for key in ("developer", "license", "version", "released"):
        if not d.get(key):
            problems.append(f"the **{INFERRED[key]}** could not be found on GitHub: add a line `{INFERRED[key]}: …` to **Notes**")
    if "checklist" not in f or re.search(r"^- \[ \] ", f["checklist"], re.M):
        problems.append("tick the checkbox at the end (free, no account or trial, downloads from the developer)")
    # the same order and fields as the hand-written files
    order = ["$schema", "id", "name", "developer", "description", "kind", "category", "tags", "license", "source", "homepage", "version", "released", "notes", "downloads"]
    return pid, {k: d[k] for k in order if k in d}, problems


def cmd_submission(args) -> int:
    """Turns a "Submit a plugin" issue into plugins/<id>.json, downloads and pins its archives
    and validates it. Writes OUT/result.json ({ok, id, name}) and OUT/comment.md (the reply on
    the issue). Never fails the job: a bad submission is a reply, not an error."""
    event = json.loads(Path(args.event).read_text(encoding="utf-8"))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pid, d, bad = manifest_from_form(form_fields(event["issue"]["body"]))
    if pid and SLUG.match(pid):
        if (PLUGINS / f"{pid}.json").exists():
            bad.append(f"`{pid}` is already listed. To update it, open a pull request that changes plugins/{pid}.json")
        asked = {k for k in INFERRED if not d.get(k)}  # already asked for above
        bad += [p for p in problems(pid, {**d, "downloads": {p: {**x, "sha256": "0" * 64, "size": 1, "bundles": ["x.vst3"]} for p, x in d.get("downloads", {}).items()}})
                if not any(p == f"missing `{k}`" or p.startswith(f"`{k}` must") for k in asked)]
        if not bad:
            bad += pin_one(pid, d)
        if not bad:
            bad += problems(pid, d)
    else:
        bad.append("the plugin name needs letters or digits")
    ok = not bad
    if ok:
        save(pid, d)
    (out / "result.json").write_text(json.dumps({"ok": ok, "id": pid, "name": d.get("name", "")}), encoding="utf-8")
    if ok:
        dls = ", ".join(f"{p} ({x['type']})" for p, x in d["downloads"].items())
        msg = f"Thanks! `plugins/{pid}.json` is ready ({dls}). A pull request follows, and the plugin check runs on Windows and Linux there."
    else:
        # name the form's fields, not the file's
        label = {v: k for k, v in FORM.items()}
        bad = [re.sub(r"`(\w+)`", lambda m: f"**{label[m[1]]}**" if m[1] in label else m[0], p) for p in bad]
        msg = ("Thanks! The submission cannot be listed yet:\n\n" + "\n".join(f"- {p}" for p in dict.fromkeys(bad))
               + "\n\nEdit the issue (… menu ▸ Edit) to fix it; the check runs again on every edit.")
    (out / "comment.md").write_text(msg + "\n", encoding="utf-8")
    print(f"{pid}: {'ok' if ok else 'not listed: ' + '; '.join(bad)}")
    return 0


# ---------------------------------------------------------------- check

def cmd_check(args) -> int:
    plat = args.platform or host_platform()
    checker = Path(args.checker).resolve()
    worst = 0
    for pid in args.ids or all_ids():
        d = load(pid)
        dl = d["downloads"].get(plat)
        if not dl or dl["type"] not in ARCHIVES:
            print(f"{pid}: nothing to check on {plat}")
            continue
        out_dir = RESULTS / pid
        out_dir.mkdir(parents=True, exist_ok=True)
        report_path = out_dir / f"{plat}.json"
        drew = False
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "archive"
            try:
                sha, size = download(dl["url"], a, dl["size"])
                if sha != dl["sha256"] or size != dl["size"]:
                    raise RuntimeError(f"the file changed since it was listed (sha256 {sha}, {size} bytes)")
                unpack(a, dl["type"], Path(tmp) / "x")
            except Exception as e:  # noqa: BLE001 - every failure is a result
                report = {"status": "fails", "checks": [{"check": "download", "ok": False, "warn": False, "detail": str(e)}]}
            else:
                # the bundles go into their own folder so the checker sees only them
                stage = Path(tmp) / "vst3"
                stage.mkdir()
                for b in dl["bundles"]:
                    src = Path(tmp) / "x" / b
                    (shutil.copytree if src.is_dir() else shutil.copy2)(src, stage / Path(b).name)
                shot = Path(tmp) / "shot.png"
                cmd = [str(checker), str(stage), "--json", str(Path(tmp) / "r.json"), "--screenshot", str(shot), "--timeout", str(args.timeout)]
                if d.get("class"):
                    cmd += ["--class", d["class"]]
                print(f"{pid} {plat}: {' '.join(cmd[1:2])}", flush=True)
                subprocess.run(cmd, check=False)
                try:
                    report = json.loads((Path(tmp) / "r.json").read_text(encoding="utf-8"))
                except FileNotFoundError:
                    report = {"status": "fails", "checks": [{"check": "checker", "ok": False, "warn": False, "detail": "the checker produced no report"}]}
                drew = shot.exists() and bool(report.get("screenshot"))
                if drew:
                    SHOTS.mkdir(exist_ok=True)
                    shutil.copy2(shot, SHOTS / f"{pid}-{plat}.png")
        report.update(version=d["version"], date=dt.date.today().isoformat(), platform=plat)
        report.pop("target", None)
        # whether this run captured a drawn editor: a blank one never shows in the catalog
        report["screenshot"] = drew
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        status = report.get("status")
        print(f"{pid} {plat}: {status}")
        worst = max(worst, {"works": 0, "issues": 0}.get(status, 1))
    return worst if args.strict else 0


# ---------------------------------------------------------------- stars

GITHUB_REPO = re.compile(r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$")


def github_repo(url: str | None) -> str | None:
    m = GITHUB_REPO.match(url or "")
    return f"{m[1]}/{m[2]}" if m else None


def load_stars() -> dict:
    try:
        return json.loads(STARS.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def cmd_stars(_args) -> int:
    """Asks GitHub how many stars each plugin's repository has. A repository that cannot be read
    this time keeps its last count, so one bad request never drops a number from the catalog."""
    old, out, failed = load_stars(), {}, 0
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    for pid in all_ids():
        repo = github_repo(load(pid).get("source"))
        if not repo:
            continue
        try:
            req = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers=headers)
            with urllib.request.urlopen(req, timeout=30) as r:
                n = json.load(r)["stargazers_count"]
            out[pid] = {"repo": repo, "stars": int(n), "date": dt.date.today().isoformat()}
        except Exception as e:  # noqa: BLE001 - keep the last count
            failed += 1
            print(f"{pid}: {repo}: {e}")
            if old.get(pid, {}).get("repo") == repo:
                out[pid] = old[pid]
    STARS.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"stars.json: {len(out)} repositories, {failed} not read")
    return 0


# ---------------------------------------------------------------- build

def png_size(path: Path) -> tuple[int, int] | None:
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def entry(pid: str, stars: dict) -> dict:
    d = load(pid)
    d.pop("$schema", None)
    d.pop("class", None)
    d["open_source"] = d["license"] in OSS
    verified = {}
    for plat in d["downloads"]:
        p = RESULTS / pid / f"{plat}.json"
        if p.exists():
            r = json.loads(p.read_text(encoding="utf-8"))
            # a result for an older version is history, not a verdict on this one
            if r.get("version") == d["version"]:
                verified[plat] = {k: r.get(k) for k in ("status", "synkopa", "date", "checks", "metrics") if k in r}
    d["verified"] = verified
    # GitHub stars of the `source` repository, as `catalog.py stars` last read them
    if (s := stars.get(pid)) and s.get("repo") == github_repo(d.get("source")):
        d["stars"] = s["stars"]
    # the editor as a current check captured it: Linux first (its own X server draws the window
    # and nothing else), Windows when Linux has none. A file is only trusted when the result for
    # the listed version says it was captured.
    for plat in ("linux-x64", "windows-x64"):
        r, shot = RESULTS / pid / f"{plat}.json", SHOTS / f"{pid}-{plat}.png"
        if not (r.exists() and shot.exists()):
            continue
        res = json.loads(r.read_text(encoding="utf-8"))
        if res.get("version") == d["version"] and res.get("screenshot") is True and (size := png_size(shot)):
            d["screenshot"] = {"url": f"{RAW}/screenshots/{pid}-{plat}.png", "width": size[0], "height": size[1]}
            break
    return d


BADGE = {"works": "✅", "issues": "⚠️", "fails": "❌"}


def status_cell(e: dict, plat: str) -> str:
    dl = e["downloads"].get(plat)
    if not dl:
        return "—"
    v = e["verified"].get(plat)
    if v:
        return BADGE.get(v["status"], "?")
    return "📦" if dl["type"] in ("installer", "page") else "⏳"


def stars_text(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def table(entries: list[dict]) -> str:
    groups = [("Instruments", "instrument"), ("Effects", "effect"), ("Bundles", "bundle")]
    out = []
    for title, kind in groups:
        rows = [e for e in entries if e["kind"] == kind]
        if not rows:
            continue
        out.append(f"### {title}\n")
        out.append("| Plugin | What it is | License | Windows | Linux |")
        out.append("|---|---|---|:-:|:-:|")
        for e in sorted(rows, key=lambda e: e["name"].lower()):
            lic = f"[{e['license']}]({e['source']})" if e["open_source"] else "freeware"
            star = f" · ★ {stars_text(e['stars'])}" if "stars" in e else ""
            name = f"[**{e['name']}**]({e['homepage']})<br><sub>{e['developer']} · {e['category']} · v{e['version']}{star}</sub>"
            out.append(f"| {name} | {e['description']} | {lic} | {status_cell(e, 'windows-x64')} | {status_cell(e, 'linux-x64')} |")
        out.append("")
    return "\n".join(out)


def cmd_build(_args) -> int:
    if cmd_validate(None):
        return 1
    stars = load_stars()
    entries = [entry(pid, stars) for pid in all_ids()]
    catalog = {
        "schema": 1,
        "generated": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "plugins": entries,
    }
    (ROOT / "catalog.json").write_text(json.dumps(catalog, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start, end = "<!-- catalog:start -->", "<!-- catalog:end -->"
    a, b = readme.index(start) + len(start), readme.index(end)
    oss = sum(e["open_source"] for e in entries)
    works = sum(any(v["status"] == "works" for v in e["verified"].values()) for e in entries)
    head = f"\n_{len(entries)} plugins · {oss} open source · {works} verified working in Synkopa_\n\n"
    readme = readme[:a] + head + table(entries) + "\n" + readme[b:]
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"catalog.json: {len(entries)} plugins")
    return 0


def cmd_summary(args) -> int:
    print(f"### {args.platform}")
    print()
    print("| plugin | status | details |")
    print("|---|---|---|")
    for p in sorted(RESULTS.glob(f"*/{args.platform}.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        bad = [f"{c['check']}: {c['detail']}" for c in r.get("checks", []) if not c.get("ok") or c.get("warn")]
        print(f"| {p.parent.name} | {BADGE.get(r.get('status'), '?')} {r.get('status')} | {'<br>'.join(bad) or 'all checks pass'} |")
    return 0


def cmd_changed(args) -> int:
    out = subprocess.run(["git", "diff", "--name-only", f"{args.base}...HEAD", "--", "plugins/"], capture_output=True, text=True, cwd=ROOT, check=True)
    ids = [Path(p).stem for p in out.stdout.split() if p.endswith(".json") and (ROOT / p).exists()]
    print(" ".join(ids))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate").set_defaults(fn=cmd_validate)
    p = sub.add_parser("pin")
    p.add_argument("ids", nargs="+")
    p.set_defaults(fn=cmd_pin)
    p = sub.add_parser("check")
    p.add_argument("ids", nargs="*")
    p.add_argument("--checker", required=True)
    p.add_argument("--platform")
    p.add_argument("--timeout", type=int, default=120)
    p.add_argument("--strict", action="store_true", help="exit 1 when a plugin fails")
    p.set_defaults(fn=cmd_check)
    sub.add_parser("stars").set_defaults(fn=cmd_stars)
    sub.add_parser("build").set_defaults(fn=cmd_build)
    p = sub.add_parser("summary")
    p.add_argument("platform")
    p.set_defaults(fn=cmd_summary)
    p = sub.add_parser("submission")
    p.add_argument("event", help="the GitHub issues event (GITHUB_EVENT_PATH)")
    p.add_argument("out", help="folder for result.json and comment.md")
    p.set_defaults(fn=cmd_submission)
    p = sub.add_parser("changed")
    p.add_argument("base")
    p.set_defaults(fn=cmd_changed)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
