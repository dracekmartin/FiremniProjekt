"""Podíl autora na souborech repa podle git blame.

Pro každý zdrojový soubor v revizi spočítá neprázdné řádky podle autora (`git blame -w -M -C`),
zařadí soubor na autorův, sdílený, cizí, generovaný nebo prázdný a zapíše CSV, souhrn v Markdownu,
export autorova git logu a manifest hashů blobů.

Příklad:
    python tools/autorstvi.py --repo c:/MLineRepos/EDISON2 --rev main --out odevzdani/autorstvi/edison2-main \
        --exclude TemplateDesigner --exclude TemplateDesigner.Tests --exclude ServiceGtfsRt --exclude .claude \
        --generated EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/API/Tree.cls --since 2026-06-01
"""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

AUTHOR = "Martin Hubata"
AUTHOR_EMAILS = {"hubata01@gmail.com", "53173774+dracekmartin@users.noreply.github.com"}
# Úloha tree-sync commituje s autorovým e-mailem, proto se pozná podle jména.
GENERATED_NAMES = {"tree-sync"}
# Česká jména tam, kde git nese jen přezdívku nebo jméno bez diakritiky; přezdívky se stejným e-mailem
# sloučí canonical_names.
ALIASES = {
    "miesbjan": "Jan Miesbauer",
    "mno333onm": "Miroslav Mráz",
    "stanislav-kaska": "Stanislav Kaška",
    "Stanislav Kaska": "Stanislav Kaška",
    "Jiri Krhanek": "Jiří Krhánek",
    "Petr Smid": "Petr Šmíd",
    "krevetka159": "Dita Chabičovská",
}
EXTENSIONS = {
    ".cs", ".xaml", ".cls", ".inc", ".mac", ".vb", ".ps1", ".psm1", ".sh", ".py",
    ".md", ".csproj", ".vbproj", ".props", ".targets",
}
AUTHOR_SHARE = 0.95
FOREIGN_SHARE = 0.05
# Repo má vlastní atributy (DevServerFact, E2EFact, WindowFact...), všechny končí na Fact nebo Theory.
TEST_ATTR = re.compile(r"^\s*\[\w*(Fact|Theory)\b", re.M)
TEST_METHOD_CLS = re.compile(r"^\s*Method\s+Test\w*\s*\(", re.M)


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                          encoding="utf-8", errors="replace").stdout


def canonical_names(repo: Path, rev: str) -> dict[str, str]:
    """E-mail -> jedno jméno člověka: přezdívky se stejným e-mailem (jk, KopecjCZ) dostanou celé jméno."""
    by_email: dict[str, Counter] = defaultdict(Counter)
    for line in git(repo, "log", "--format=%an%x09%ae", rev).splitlines():
        name, _, email = line.partition("\t")
        by_email[email.lower()][name] += 1
    names = {}
    for email, counts in by_email.items():
        best = max(counts, key=lambda n: (" " in n, counts[n]))
        names[email] = ALIASES.get(best, best)
    return names


def who(name: str, email: str, names: dict[str, str]) -> str:
    """Autor, generováno, nebo jméno jiného člověka."""
    if name in GENERATED_NAMES:
        return "generováno"
    if name == AUTHOR or email in AUTHOR_EMAILS:
        return "autor"
    return ALIASES.get(name) or names.get(email.lower()) or name


def files_in(repo: Path, rev: str, paths: list[str], excludes: list[str]) -> list[str]:
    listed = git(repo, "-c", "core.quotePath=false", "ls-tree", "-r", "--name-only", rev, "--", *paths).splitlines()
    return [f for f in listed
            if Path(f).suffix.lower() in EXTENSIONS
            and not any(f == e or f.startswith(e.rstrip("/") + "/") for e in excludes)]


def blame(repo: Path, rev: str, path: str, ignore_revs: list[str], names: dict[str, str],
          since: int | None) -> Counter:
    """Neprázdné řádky podle autora; klíč "autor-pred" = autorovy řádky starší než `since`."""
    # Prázdný ignoreRevsFile: globální konfigurace stroje nesmí tiše ubrat commity, které souhrn neuvádí.
    args = ["-c", "blame.ignoreRevsFile=", "blame", "-w", "-M", "-C", "--line-porcelain"]
    for r in ignore_revs:
        args += ["--ignore-rev", r]
    out = git(repo, *args, rev, "--", path)
    counts: Counter = Counter()
    name = email = ""
    time = 0
    for line in out.splitlines():
        if line.startswith("author "):
            name = line[7:]
        elif line.startswith("author-mail "):
            email = line[12:].strip("<>")
        elif line.startswith("author-time "):
            time = int(line[12:])
        elif line.startswith("\t"):
            if line[1:].strip():
                key = who(name, email, names)
                counts[key] += 1
                if key == "autor" and since is not None and time < since:
                    counts["autor-pred"] += 1
    return counts


def classify(counts: Counter, generated: bool) -> str:
    total = counts.total() - counts["autor-pred"]
    if total == 0:
        return "prázdný"
    if generated or counts["generováno"] * 2 > total:
        return "generovaný"
    share = counts["autor"] / total
    if share >= AUTHOR_SHARE:
        return "autorův"
    if share < FOREIGN_SHARE:
        return "cizí"
    return "sdílený"


def is_test_path(path: str) -> bool:
    """Soubor v testovém projektu nebo testové složce Caché (`*Tests`, `Tests/`)."""
    return any(part.endswith("Tests") for part in path.split("/")[:-1])


def count_tests(repo: Path, rev: str, path: str) -> int:
    if not is_test_path(path):
        return 0
    text = git(repo, "show", f"{rev}:{path}")
    if path.endswith(".cs"):
        return len(TEST_ATTR.findall(text))
    if path.endswith(".cls"):
        return len(TEST_METHOD_CLS.findall(text))
    return 0


def top_dir(path: str, depth: int) -> str:
    parts = path.split("/")
    return "/".join(parts[:depth]) if len(parts) > depth else "/".join(parts[:-1]) or "."


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--rev", required=True)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--path", action="append", default=[], help="složka nebo soubor (bez globů), jinak celé repo")
    ap.add_argument("--exclude", action="append", default=[], help="vynechaná složka nebo soubor")
    ap.add_argument("--generated", action="append", default=[],
                    help="soubor, který vzniká generátorem: všechny jeho řádky jdou do skupiny generováno")
    ap.add_argument("--ignore-rev", action="append", default=[], help="commit, který jen přesouvá řádky")
    ap.add_argument("--since", help="začátek projektu (YYYY-MM-DD): log od něj, starší řádky autora zvlášť")
    ap.add_argument("--depth", type=int, default=1, help="hloubka složek v souhrnu")
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()

    commit = git(a.repo, "rev-parse", a.rev).strip()
    files = files_in(a.repo, commit, a.path, a.exclude)
    if not files:
        raise SystemExit(f"V {a.rev} není žádný soubor s podporovanou příponou v {a.path or 'repu'}.")
    names = canonical_names(a.repo, commit)
    since = int(datetime.fromisoformat(a.since).replace(tzinfo=timezone.utc).timestamp()) if a.since else None
    generated = set(a.generated)

    def measure(f: str) -> Counter:
        c = blame(a.repo, commit, f, a.ignore_rev, names, since)
        if f in generated:
            c = Counter({"generováno": c.total() - c["autor-pred"]})
        return c

    with ThreadPoolExecutor(a.jobs) as pool:
        counts = dict(zip(files, pool.map(measure, files)))
        tests = dict(zip(files, pool.map(lambda f: count_tests(a.repo, commit, f), files)))

    a.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for f in files:
        c = counts[f]
        total = c.total() - c["autor-pred"]
        others = {k: v for k, v in c.items() if k not in ("autor", "autor-pred", "generováno")}
        rows.append({
            "soubor": f, "trida": classify(c, f in generated), "radky": total, "autor": c["autor"],
            "autor_pred_projektem": c["autor-pred"], "generovano": c["generováno"], "ostatni": sum(others.values()),
            "podil_autora": f"{c['autor'] / total:.3f}" if total else "",
            "testy": tests[f],
            "ostatni_autori": "; ".join(f"{k} {v}" for k, v in sorted(others.items(), key=lambda kv: -kv[1])),
        })
    with open(a.out / "autorstvi.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    tree = {line.split("\t", 1)[1]: line.split()[2]
            for line in git(a.repo, "-c", "core.quotePath=false", "ls-tree", "-r", commit, "--", *a.path).splitlines()}
    with open(a.out / "manifest.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.writelines(f"{tree[f]}  {f}\n" for f in files)

    log_args = ["log", "--no-merges", "--fixed-strings", "--date=iso", "--stat", "--format=%h %ad %an%n    %s",
                f"--author={AUTHOR} <", *[f"--author=<{e}>" for e in AUTHOR_EMAILS], commit]
    if a.since:
        log_args.insert(1, f"--since={a.since}")
    pathspec = [*(a.path or ["."]), *[f":(exclude){e}" for e in a.exclude]]
    log = git(a.repo, *log_args, "--", *pathspec)
    # tree-sync má autorův e-mail, --author ho propustí: jeho commity se z exportu vyřadí.
    entries = re.split(r"(?m)^(?=[0-9a-f]{7,} \d{4}-)", log)
    kept = [e for e in entries if e.strip() and not any(f" {g}\n" in e.split("\n", 1)[0] + "\n" for g in GENERATED_NAMES)]
    (a.out / "git-log-autor.txt").write_text("".join(kept), encoding="utf-8")

    write_summary(a, commit, rows, len(kept))


def write_summary(a, commit: str, rows: list[dict], commits: int) -> None:
    by_class = Counter(r["trida"] for r in rows)
    lines_all = sum(r["radky"] for r in rows)
    lines_author = sum(r["autor"] for r in rows)
    lines_before = sum(r["autor_pred_projektem"] for r in rows)
    lines_gen = sum(r["generovano"] for r in rows)
    people: Counter = Counter()
    for r in rows:
        for part in filter(None, r["ostatni_autori"].split("; ")):
            name, n = part.rsplit(" ", 1)
            people[name] += int(n)
    dirs: dict[str, Counter] = defaultdict(Counter)
    for r in rows:
        d = dirs[top_dir(r["soubor"], a.depth)]
        d["radky"] += r["radky"]
        d["autor"] += r["autor"]
        d["generovano"] += r["generovano"]
        d["soubory"] += 1
        d["testy_autor"] += r["testy"] if r["trida"] == "autorův" else 0

    pct = lambda x, y: f"{100 * x / y:.1f} %" if y else "-"
    since = f" od {a.since}" if a.since else ""
    out = [
        f"# Autorství: {a.repo.name} `{commit[:8]}`",
        "",
        f"Revize `{commit}`, metoda `git blame -w -M -C`, počítají se neprázdné řádky souborů s příponou "
        f"{', '.join(sorted(EXTENSIONS))}.",
        f"Rozsah: {'jen ' + ', '.join(a.path) if a.path else 'celé repo'}. Vynecháno: {', '.join(a.exclude) or 'nic'}. "
        f"Generované soubory: {', '.join(a.generated) or 'žádné'}. "
        f"Ignorované commity: {', '.join(a.ignore_rev) or 'žádné'}.",
        f"Autorův soubor má aspoň {AUTHOR_SHARE:.0%} řádků autora, cizí méně než {FOREIGN_SHARE:.0%}, "
        "generovaný je soubor generátoru nebo má víc než polovinu řádků od úlohy tree-sync.",
        "Řádky se počítají za celou historii, export logu jen za období projektu. Blame nevidí kód přenesený "
        "z jiného repa: přepsaný kód se počítá tomu, kdo ho zapsal.",
        "Manifest uvádí hash git blobu (ne SHA-1 souboru), ověřuje se proti `git ls-tree -r <revize>`.",
        "",
        f"- Soubory: {len(rows)} ({', '.join(f'{k} {v}' for k, v in by_class.most_common())})",
        f"- Řádky: {lines_all}, autor {lines_author} ({pct(lines_author, lines_all)}), "
        f"generováno {lines_gen} ({pct(lines_gen, lines_all)})",
        *([f"- Z autorových řádků vzniklo před {a.since}: {lines_before} ({pct(lines_before, lines_author)})"]
          if a.since else []),
        f"- Ostatní: {', '.join(f'{k} {v}' for k, v in people.most_common())}",
        f"- Autorovy commity v exportu logu{since} (bez merge a bez tree-sync): {commits}",
        f"- Testy v autorových souborech: {sum(r['testy'] for r in rows if r['trida'] == 'autorův')}",
        "",
        "## Po složkách",
        "",
        "| Složka | Soubory | Řádky | Autor | Generováno | Testy autora |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for d, c in sorted(dirs.items(), key=lambda kv: -kv[1]["radky"]):
        out.append(f"| `{d}` | {c['soubory']} | {c['radky']} | {pct(c['autor'], c['radky'])} | "
                   f"{c['generovano']} | {c['testy_autor']} |")
    for title, cls in (("Sdílené soubory", "sdílený"), ("Cizí soubory", "cizí")):
        part = sorted((r for r in rows if r["trida"] == cls), key=lambda r: -(r["ostatni"]))
        if not part:
            continue
        out += ["", f"## {title}", "", "| Soubor | Řádky | Autor | Ostatní |", "| --- | ---: | ---: | --- |"]
        out += [f"| `{r['soubor']}` | {r['radky']} | {pct(r['autor'], r['radky'])} | {r['ostatni_autori']} |"
                for r in part]
    (a.out / "AUTORSTVI.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
