#!/usr/bin/env python3
"""Download the datasets the user approved, with safety checks (copied from the economics series, 2026-12-11).

Only the sources listed in SOURCES are fetched. Their list and licences are in
sources/BATCH_BOOKS_1_4_7.md (user approval 2026-12-11). A new source needs the user's
approval first (workspace rule) before it is added here.

The user's safety rules, 2026-11-20:
  1. Official domains only. Every URL and every redirect hop must be HTTPS and on
     ALLOWED_HOSTS.
  2. No macros. A workbook carrying VBA (xl/vbaProject.bin, or a macroEnabled
     content type) is rejected. Workbooks are read only with pandas/openpyxl,
     which never run macros.
  3. No executables. An archive is listed BEFORE extraction and is rejected
     whole if any member has a forbidden extension, is a symlink, escapes the
     target directory, or is unreasonably large. Only data and documentation
     extensions are extracted. Every file kept is then checked for executable
     magic bytes (MZ, ELF, #!).
  4. A virus scan follows: Windows Defender over data/raw (tools/scan_data.sh).

Run from the repo root as   .venv/bin/python -I tools/fetch_data.py [key ...]
(-I: never import anything from the data directories). Each source lands in its
own new directory data/raw/<key>/. A directory that already exists is skipped
unless --force is given. The manifest goes to data/MANIFEST.json and
data/MANIFEST.md.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import http.client
import json
import stat
import sys
import urllib.parse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
UA = "one-course-data-fetch/1.0"

ALLOWED_HOSTS = {   # the five sources the user approved on 2026-12-11 (books 1, 4, 7 run)
    "servicios.ine.es",                                    # INE Spain, Tempus API CSV (www.ine.es lacks its chain)
    "datasets.cbs.nl",                                     # CBS StatLine bulk CSV
    "www.insee.fr",                                        # INSEE Base Tous salariés, fichier détail
    "www.gov.br",                                          # MTE, RAIS aggregated tables
    "www.ons.gov.uk",                                      # ONS ASHE
    "www.stats.gov.sa",                                    # GASTAT, approved 2026-12-11 (second round)
}
# Path restrictions for shared-infrastructure hosts: only these prefixes are fetched.
PATH_PREFIX = {
}
GITHUB_OWNER_PREFIX = "/open-numbers/"                     # raw.githubusercontent.com: this owner only

DATA_EXT = {".csv", ".tsv", ".txt", ".dta", ".xlsx", ".xls", ".md", ".json", ".gz", ".xml"}
FORBIDDEN_EXT = {
    ".exe", ".bat", ".cmd", ".com", ".scr", ".pif", ".js", ".jse", ".vbs", ".vbe", ".wsf",
    ".wsh", ".ps1", ".psm1", ".sh", ".bash", ".py", ".pyc", ".pyw", ".pl", ".rb", ".php",
    ".jar", ".class", ".msi", ".msp", ".dll", ".so", ".dylib", ".lnk", ".hta", ".reg",
    ".xlsm", ".xlsb", ".xltm", ".xlam", ".docm", ".dotm", ".pptm", ".potm", ".ppam",
    ".app", ".apk", ".deb", ".rpm", ".bin", ".elf", ".cpl", ".inf", ".iso", ".img", ".vhd",
}
EXEC_MAGIC = (b"MZ", b"\x7fELF", b"#!", b"\xca\xfe\xba\xbe", b"\xcf\xfa\xed\xfe")
MAX_DOWNLOAD = 400 * 2**20          # bytes per file
MAX_UNCOMPRESSED = 3 * 2**30        # bytes per archive
MAX_RATIO = 200                     # zip-bomb guard (uncompressed / compressed, per member)


# key -> list of (url, filename, kind); kind in xlsx | csv | zip | dta | tsvgz | text
ONS = "https://www.ons.gov.uk/file?uri=/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/"
RAIS = ("https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/acoes-e-programas/"
        "programas-projetos-acoes-obras-e-atividades/estatisticas-trabalho/rais/rais-2025/")
SOURCES: dict[str, list[tuple[str, str, str]]] = {
    # INE Encuesta Cuatrienal de Estructura Salarial 2022: 36830 means/percentiles by CNO-11 subgroup;
    # 36865 occupation (major group) by age
    "ine_ees2022": [("https://servicios.ine.es/wstempus/csv/ES/DATOS_TABLA/%s" % t, "ine_%s.csv" % t, "text")
                    for t in ("36830", "36865")],
    # CBS 86355NED Werknemers; uurloon en beroep (BRC 2014), 2013-2025
    "cbs_86355": [("https://datasets.cbs.nl/csv/CBS/nl/86355NED", "86355NED.zip", "zip")],
    # INSEE Base Tous salariés 2023, fichier détail postes (1/12 sample, pay in bands)
    "insee_bts2023": [("https://www.insee.fr/fr/statistiques/fichier/8730395/FD_POSTAN_2023_csv.zip",
                       "FD_POSTAN_2023_csv.zip", "zip")],
    # RAIS 2025 aggregated tables (MTE)
    "rais2025": [(RAIS + "rais-2025-tabelas.xlsx", "rais-2025-tabelas.xlsx", "xlsx")],
    # ONS ASHE 2025 revised: table 14 (4-digit SOC 2020), table 20 (age group by 2-digit SOC)
    "ashe2025r": [(ONS + "occupation4digitsoc2010ashetable14/2025revised/ashetable142025revised.zip",
                   "ashetable142025revised.zip", "zip"),
                  (ONS + "agegroupbyoccupation2digitsocashetable20/2025revised/ashetable202025revised.zip",
                   "ashetable202025revised.zip", "zip")],
    # GASTAT Register-based Labour Market Statistics Q2 2026 (EN): average monthly wage by occupation
    # group and nationality (user approval 2026-12-11, second round). REJECTED on fetch 2026-12-11: the
    # xlsx has a binary part; per the user's rule it is never used and the check is never relaxed.
    "gastat_rlms_2026q2": [("https://www.stats.gov.sa/documents/20117/2435273/"
                            "Register-based+Labour+Market+Statistics-+Q2+2026+EN.xlsx/"
                            "fbbb6b2c-5d38-ae17-3cab-a54c3df75356",
                            "gastat_rlms_2026q2_en.xlsx", "xlsx")],
}


class Rejected(Exception):
    pass


def check_url(url: str) -> urllib.parse.SplitResult:
    u = urllib.parse.urlsplit(url)
    if u.scheme != "https":
        raise Rejected(f"not https: {url}")
    if u.hostname not in ALLOWED_HOSTS:
        raise Rejected(f"host not allowed: {u.hostname}")
    if u.hostname == "raw.githubusercontent.com" and not u.path.startswith(GITHUB_OWNER_PREFIX):
        raise Rejected(f"GitHub path outside open-numbers: {u.path}")
    if u.hostname in PATH_PREFIX and not u.path.startswith(PATH_PREFIX[u.hostname]):
        raise Rejected(f"path outside {PATH_PREFIX[u.hostname]} on {u.hostname}: {u.path}")
    return u


def download(url: str, dest: Path) -> list[str]:
    """GET with manual redirects; every hop is checked against the allowlist."""
    hops = []
    for _ in range(6):
        u = check_url(url)
        hops.append(url.split("?X-Amz")[0])
        conn = http.client.HTTPSConnection(u.hostname, timeout=120)
        path = u.path + (("?" + u.query) if u.query else "")
        conn.request("GET", path, headers={"User-Agent": UA})
        r = conn.getresponse()
        if r.status in (301, 302, 303, 307, 308):
            url = urllib.parse.urljoin(url, r.getheader("Location"))
            r.read()
            conn.close()
            continue
        if r.status != 200:
            raise Rejected(f"HTTP {r.status} for {url}")
        n = 0
        with open(dest, "wb") as f:
            while chunk := r.read(1 << 20):
                n += len(chunk)
                if n > MAX_DOWNLOAD:
                    raise Rejected(f"larger than {MAX_DOWNLOAD} bytes")
                f.write(chunk)
        conn.close()
        return hops
    raise Rejected("too many redirects")


def head_bytes(p: Path, n: int = 8) -> bytes:
    with open(p, "rb") as f:
        return f.read(n)


def no_exec_magic(p: Path) -> None:
    h = head_bytes(p)
    if any(h.startswith(m) for m in EXEC_MAGIC):
        raise Rejected(f"executable magic bytes in {p.name}")


def check_xlsx(p: Path) -> None:
    if not zipfile.is_zipfile(p):
        raise Rejected(f"{p.name} is not an OOXML (zip) workbook")
    with zipfile.ZipFile(p) as z:
        names = z.namelist()
        if "[Content_Types].xml" not in names:
            raise Rejected(f"{p.name}: no [Content_Types].xml")
        if any("vbaProject" in n or n.lower().endswith(".bin") for n in names):
            raise Rejected(f"{p.name}: contains a VBA/binary part (macros)")
        ct = z.read("[Content_Types].xml").decode("utf-8", "replace")
        if "macroEnabled" in ct or "vbaProject" in ct:
            raise Rejected(f"{p.name}: macro-enabled content type")
        for n in names:
            if Path(n).suffix.lower() in FORBIDDEN_EXT:
                raise Rejected(f"{p.name}: embedded {n}")


def check_text(p: Path) -> None:
    no_exec_magic(p)
    with open(p, "rb") as f:
        sample = f.read(1 << 16)
    if b"\x00" in sample:
        raise Rejected(f"{p.name}: binary content in a text file")
    sample.decode("utf-8", "replace")


def check_dta(p: Path) -> None:
    h = head_bytes(p, 11)
    # Stata 13+ starts with "<stata_dta>"; older formats start with a version byte 0x66-0x73.
    if not (h.startswith(b"<stata_dta>") or h[0] in range(0x66, 0x74)):
        raise Rejected(f"{p.name}: not a Stata file")


def check_gz(p: Path) -> None:
    if head_bytes(p, 2) != b"\x1f\x8b":
        raise Rejected(f"{p.name}: not gzip")


def safe_extract(p: Path, outdir: Path) -> list[str]:
    """List first; reject the whole archive on any bad member; then extract data files only."""
    if not zipfile.is_zipfile(p):
        raise Rejected(f"{p.name}: not a zip")
    kept, skipped = [], []
    with zipfile.ZipFile(p) as z:
        infos = z.infolist()
        total = 0
        for i in infos:
            name = i.filename
            mode = i.external_attr >> 16
            if stat.S_ISLNK(mode):
                raise Rejected(f"{p.name}: symlink member {name}")
            pp = Path(name)
            if pp.is_absolute() or ".." in pp.parts or name.startswith(("/", "\\")):
                raise Rejected(f"{p.name}: path escape {name}")
            if pp.suffix.lower() in FORBIDDEN_EXT:
                raise Rejected(f"{p.name}: forbidden member {name}")
            total += i.file_size
            if i.compress_size and i.file_size / i.compress_size > MAX_RATIO and i.file_size > 2**20:
                raise Rejected(f"{p.name}: compression ratio of {name} too high")
        if total > MAX_UNCOMPRESSED:
            raise Rejected(f"{p.name}: {total} bytes uncompressed")
        for i in infos:
            if i.is_dir():
                continue
            if Path(i.filename).suffix.lower() not in DATA_EXT or i.filename.startswith("__MACOSX/") \
                    or Path(i.filename).name.startswith("._"):
                skipped.append(i.filename)
                continue
            target = (outdir / i.filename).resolve()
            if outdir.resolve() not in target.parents:
                raise Rejected(f"{p.name}: path escape {i.filename}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(i) as src, open(target, "wb") as dst:
                while chunk := src.read(1 << 20):
                    dst.write(chunk)
            no_exec_magic(target)
            if target.suffix.lower() == ".xlsx":
                check_xlsx(target)
            kept.append(i.filename)
    if skipped:
        print(f"    not extracted (not a data extension): {skipped}")
    return kept


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def fetch(key: str, force: bool) -> dict:
    d = RAW / key
    if d.exists() and any(d.iterdir()) and not force:
        print(f"[skip] {key}: {d} is not empty")
        return {}
    d.mkdir(parents=True, exist_ok=True)
    rec = {"key": key, "date": dt.date.today().isoformat(), "files": []}
    for url, fname, kind in SOURCES[key]:
        dest = d / fname
        print(f"[get ] {key}: {fname}")
        hops = download(url, dest)
        try:
            if kind == "xlsx":
                check_xlsx(dest)
            elif kind in ("csv", "text"):
                check_text(dest)
            elif kind == "dta":
                check_dta(dest)
            elif kind == "tsvgz":
                check_gz(dest)
            elif kind == "zip":
                extracted = safe_extract(dest, d / (dest.stem + "_extracted"))
                print(f"    extracted {len(extracted)} data files")
        except Rejected:
            dest.unlink()          # one named file: the download just made
            raise
        rec["files"].append({"name": fname, "url": url, "hops": hops,
                             "bytes": dest.stat().st_size, "sha256": sha256(dest)})
    return rec


def write_manifest(recs: list[dict]) -> None:
    mj = ROOT / "data" / "MANIFEST.json"
    old = json.loads(mj.read_text()) if mj.exists() else {}
    for r in recs:
        if r:
            old[r["key"]] = r
    mj.write_text(json.dumps(old, indent=1, sort_keys=True) + "\n")
    lines = ["# data/raw manifest (written by tools/fetch_data.py)", "",
             "Approved by the user 2026-12-11; licences in sources/BATCH_BOOKS_1_4_7.md.", "",
             "| Key | File | Bytes | sha256 | Downloaded | URL |", "|---|---|---:|---|---|---|"]
    for k in sorted(old):
        for f in old[k]["files"]:
            lines.append(f"| {k} | {f['name']} | {f['bytes']:,} | `{f['sha256'][:16]}…` | "
                         f"{old[k]['date']} | {f['url'].split('?X-Amz')[0]} |")
    (ROOT / "data" / "MANIFEST.md").write_text("\n".join(lines) + "\n")


def main(argv: list[str]) -> int:
    force = "--force" in argv
    keys = [a for a in argv if not a.startswith("--")] or list(SOURCES)
    recs, bad = [], []
    for k in keys:
        if k not in SOURCES:
            print(f"unknown source {k}")
            return 2
        try:
            recs.append(fetch(k, force))
        except (Rejected, OSError, http.client.HTTPException) as e:
            print(f"[FAIL] {k}: {e}")
            bad.append(k)
    write_manifest(recs)
    print("rejected or failed:", bad or "none")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
