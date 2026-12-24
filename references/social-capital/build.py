# SPDX-License-Identifier: Apache-2.0
"""Build the Markdown and RIS catalogues with Python 3.9+. Use --check to read only."""

import argparse
import csv
import re
import sys
import unicodedata
from html import escape
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parent
SOURCES = {"F": "foundations.tsv", "R": "relationships.tsv",
           "C": "contexts.tsv", "N": "inference.tsv", "X": "notices.tsv"}
HEADER = "id year authors title venue url level locator".split()
LEVELS = {"abstract", "body", "tables", "record"}
LANGUAGES = ("[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · "
             "[Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)")
DOI = "https://doi.org/"
# Match the entire public record URL, including its path and allowed query fields.
RECORDS = re.compile(
    r"https://(?:pubmed\.ncbi\.nlm\.nih\.gov/[0-9]+/?"
    r"|pmc\.ncbi\.nlm\.nih\.gov/articles/PMC[0-9]+/?"
    r"|scholar\.kyobobook\.co\.kr/article/detail/[0-9]+"
    r"|iucat\.iu\.edu/catalog/[0-9]+"
    r"|www\.bibliovault\.org/BV\.book\.epl\?ISBN=[0-9]{13}"
    r"|academic\.oup\.com/book/[0-9]+/chapter-abstract/[0-9]+"
    r"|www\.dbpia\.co\.kr/journal/articleDetail\?nodeId=NODE[0-9]+)"
)
PAGES = r"([A-Za-z]*[0-9]+)(?:[-–]([A-Za-z]*[0-9]+))?"
JOURNAL = re.compile(r"(.+?) ([0-9]+[A-Za-z]*)(?: ?\(([^()]+)\))?, " + PAGES)
CHAPTER = re.compile(r"(.+?), ([^,]+)(?:, (Chapter [0-9]+))?(?:, " + PAGES + r")?")


def public_url(url):
    if RECORDS.fullmatch(url):
        return url.rstrip("/")
    if url.startswith(DOI):
        key = unquote(url[len(DOI):]).casefold()
        if (re.fullmatch(r"10\.[0-9]{4,9}/[a-z0-9._:;()+/-]+", key)
                and not any(s in key for s in ("//", "..", ".pdf", "https:", "http:"))):
            return DOI + key
    raise ValueError("expected a DOI or an approved public record URL")


def venue_fields(row):
    """Split the citation into RIS fields. Keep e-locators in SP without an EP."""
    source = row["venue"]
    if row["id"] == "F07":
        return "BOOK", [("PB", source)]
    if row["id"] in {"F12", "C09", "F17", "F19", "F20", "C23"}:
        match = CHAPTER.fullmatch(source)
        if not match:
            raise ValueError("expected book title, publisher, chapter and pages")
        book, publisher, chapter, first, last = match.groups()
        if not chapter and not first:
            raise ValueError("chapter number or pages required")
        fields = [("T2", book), ("PB", publisher), ("SE", chapter)]
        if row["id"] == "F17":
            fields.append(("SN", "0-684-83283-6"))
        if row["id"] == "F19":
            fields.append(("ED", "Wolff, K. H."))
        if row["id"] == "F20":
            fields.append(("ED", "Richardson, J. G."))
        kind = "CHAP"
    else:
        match = JOURNAL.fullmatch(source)
        if not match:
            raise ValueError("expected journal, volume, optional issue and pages")
        journal, volume, issue, first, last = match.groups()
        fields = [("JO", journal), ("VL", volume), ("IS", issue)]
        kind = "JOUR"
    return kind, fields + [("SP", first), ("EP", last)]


def read_sources(folder):
    rows = []
    seen = {"id": {}, "title": {}, "url": {}}
    for prefix, filename in SOURCES.items():
        with (folder / filename).open(encoding="utf-8", newline="") as stream:
            reader = csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
            if next(reader, None) != HEADER:
                raise ValueError(f"{filename}: invalid header")
            count = 0
            for number, cells in enumerate(reader, 2):
                where = f"{filename}:{number}"
                if len(cells) != len(HEADER) or any(not s or s.strip() != s for s in cells):
                    raise ValueError(f"{where}: expected eight nonempty, trimmed fields")
                row = dict(zip(HEADER, cells))
                for key, value in row.items():
                    if not value.isprintable() or (key != "url" and re.search(
                            r"://|www\.|@|\\\\|[A-Za-z]:\\", value, re.I)):
                        raise ValueError(f"{where}: unexpected text or link in {key}")
                count += 1
                if row["id"] != f"{prefix}{count:02d}":
                    raise ValueError(f"{where}: expected {prefix}{count:02d}")
                if not re.fullmatch(r"[1-9][0-9]{3}", row["year"]):
                    raise ValueError(f"{where}: invalid year")
                if any(not author.strip() for author in row["authors"].split(";")):
                    raise ValueError(f"{where}: missing author")
                if row["level"] not in LEVELS:
                    raise ValueError(f"{where}: unknown evidence level")
                try:
                    # A print-only secondary citation must not borrow a different work's DOI.
                    if row["url"] == "-" and (row["id"], row["level"]) in {
                            ("F19", "record"), ("F20", "body")}:
                        url_key = "print:" + row["id"]
                    else:
                        url_key = public_url(row["url"])
                    venue_fields(row)
                except ValueError as exc:
                    raise ValueError(f"{where}: {exc}") from exc
                title = unicodedata.normalize("NFKC", row["title"]).casefold()
                title_key = "".join(c for c in title if c.isalnum())
                # Separate journal notices can share an identical title.
                if prefix == "X":
                    title_key += row["year"]
                if not title_key:
                    raise ValueError(f"{where}: invalid title")
                for key, value in (("id", row["id"]), ("title", title_key), ("url", url_key)):
                    if value in seen[key]:
                        raise ValueError(f"{where}: duplicate {key} from {seen[key][value]}")
                    seen[key][value] = where
                rows.append(row)
            if not count:
                raise ValueError(f"{filename}: no records")
    ids = {r["id"] for r in rows}
    if set(CORRECTIONS) != {k for k in ids if k.startswith("X")} or not set(CORRECTIONS.values()) <= ids:
        raise ValueError("check notice and work identifiers")
    return rows


def related(key):
    if key in CORRECTIONS:
        return [CORRECTIONS[key]]
    return [k for k, v in CORRECTIONS.items() if v == key]


def md(text):
    return re.sub(r"([\\*_\[\]\x60~])", r"\\\1", escape(text, quote=False))


CORRECTIONS = {"X01": "N12", "X02": "N12", "X03": "R31"}

TOPICS = [
    ("F01", "F20", "사회자본과 중개 · Social capital and brokerage · 社会関係資本と仲介 · Capital social e intermediación · Capital social e intermediação"),
    ("R01", "R32", "관계와 지지 · Ties and support · つながりと支援 · Vínculos y apoyo · Laços e apoio"),
    ("C01", "C23", "교육, 도시와 건강 · Education, cities and health · 教育・都市・健康 · Educación, ciudades y salud · Educação, cidades e saúde"),
    ("N01", "N09", "영향과 동류성 · Influence and homophily · 影響と同類性 · Influencia y homofilia · Influência e homofilia"),
    ("N10", "N12", "선거와 학교 실험 · Elections and schools · 選挙と学校 · Elecciones y escuelas · Eleições e escolas"),
    ("N13", "N17", "신뢰와 건강 · Trust and health · 信頼と健康 · Confianza y salud · Confiança e saúde"),
    ("N18", "N27", "설문과 결측 · Surveys and missing data · 調査と欠測 · Encuestas y datos faltantes · Pesquisas e dados ausentes"),
    ("N28", "N30", "온두라스 현장실험 · Honduras field trials · ホンジュラスの実験 · Experimentos en Honduras · Experimentos em Honduras"),
    ("N31", "N36", "관계의 변화 · Network dynamics · 関係の変化 · Dinámica de redes · Dinâmica das redes"),
    ("N37", "N42", "계층과 구조적 공백 · Class and structural holes · 階層と構造的空隙 · Clase y agujeros estructurales · Classe e buracos estruturais"),
    ("N43", "N48", "질적·혼합 연구 · Qualitative and mixed methods · 質的・混合研究 · Métodos cualitativos y mixtos · Métodos qualitativos e mistos"),
    ("N49", "N53", "한국 및 이주 연구 · Korea and migration · 韓国と移住 · Corea y migración · Coreia e migração"),
    ("X01", "X03", "정정 공지 · Corrections · 訂正 · Correcciones · Correções"),
]



def read_review(folder, rows):
    """Independent review of c83327f, distinct from the authors' original reading."""
    records = {}
    with (folder / "studies/review-05.tsv").open(encoding="utf-8", newline="") as f:
        table = csv.DictReader(f, delimiter="\t")
        if table.fieldnames != "id scope level version locator method comparison status".split():
            raise ValueError("invalid review schema")
        for record in table:
            key = record["id"]
            if (key in records or key not in {r["id"] for r in rows}
                    or None in record or not all(record.values())
                    or record["scope"] not in ("core", "additional")
                    or record["level"] not in tuple("ABCDEF")
                    or record["comparison"] not in ("Fable", "Opus", "none")
                    or record["status"] not in ("compared", "pending", "limited")):
                raise ValueError(f"invalid review row {key}")
            compared = record["status"] == "compared"
            if (compared != (record["level"] in "ABC")
                    or compared != (record["comparison"] != "none")):
                raise ValueError(f"invalid review scope for {key}")
            records[key] = record
    for group, counts in [("core", (19, 9, 0)), ("additional", (3, 4, 4))]:
        group_status = [r["status"] for r in records.values() if r["scope"] == group]
        if tuple(group_status.count(s) for s in ("compared", "pending", "limited")) != counts:
            raise ValueError("Check changes against the review of c83327f")
    return records


# Retain the existing links to the corresponding records when adding DOIs.
ALSO = {
    "C05": "https://scholar.kyobobook.co.kr/article/detail/4010028081460",
    "R29": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3258516/",
    "R32": "https://pubmed.ncbi.nlm.nih.gov/3399889/",
}


def catalogue(rows, review):
    nav = " · ".join(f"[{key}](#group-{key.lower()})" for key in SOURCES)
    blocks = ["# wom", LANGUAGES, nav]
    covered = []
    for key, last, caption in TOPICS:
        if key[0] != last[0]:
            raise ValueError(f"mismatched topic range {key} to {last}")
        covered.extend(f"{key[0]}{i:02d}" for i in range(int(key[1:]), int(last[1:]) + 1))
        blocks.append(f"[{key}–{last}](#{key.lower()}) · {caption}")
    if covered != [row["id"] for row in rows]:
        raise ValueError("update TOPICS to cover each record once, in order")
    for prefix in SOURCES:
        group = [r for r in rows if r["id"].startswith(prefix)]
        blocks.extend([f'<a name="group-{prefix.lower()}"></a>', f"## {prefix}",
                       " · ".join(f"[{r['id']}](#{r['id'].lower()})" for r in group)])
        for row in group:
            key, url = row["id"], row["url"]
            link = f"[{md(url)}](<{url}>) · " if url != "-" else ""
            blocks.extend([
                f'<a name="{key.lower()}"></a>',
                f'### [{key}](#group-{prefix.lower()}) · {md(row["title"])}',
                f'{md(row["authors"])} ({row["year"]}). *{md(row["venue"])}*',
                f'{link}**{row["level"]}** · {md(row["locator"])}',
            ])
            if key in ALSO:
                blocks.append(f"↳ [Record]({ALSO[key]})")
            if key in review:
                check = review[key]
                blocks.append(f"[05 · {check['level']} · {check['status']}](studies/review-05.tsv) · "
                              f"{md(check['version'])} · {md(check['locator'])} · "
                              f"{md(check['method'])} · [scope](studies/claims/README.en.md#coverage)")
            if key in {"F18", "F19"}:
                blocks.append("↳ [F15](#f15)")
            if key == "F15":
                blocks.append("↳ [F18](#f18) · [F19](#f19)")
            if key in ("N29", "N30"):
                other = "N30" if key == "N29" else "N29"
                blocks.append(f"↳ [{other}](#{other.lower()})")
            if related(key):
                blocks.append("↳ " + " · ".join(f"[{k}](#{k.lower()})" for k in related(key)))
        blocks.append(nav)
    return "\n\n".join(blocks) + "\n"


def ris_author(name):
    # Preserve single-token names and already inverted names.
    if "," in name or " " not in name:
        return name
    if name in {"Marcel Van Aken", "Jennifer Van Hook"}:
        first, last = name.split(" ", 1)
        return f"{last}, {first}"
    if name == "Eva M. Meyersson Milgrom":
        return "Meyersson Milgrom, Eva M."
    if name == "Isidro Maya Jariego":
        return "Maya Jariego, Isidro"
    if name == "Hein de Vries":
        return "de Vries, Hein"
    if name == "Janneke van Houts":
        return "van Houts, Janneke"
    given, surname = name.rsplit(" ", 1)
    return f"{surname}, {given}"


def ris(rows):
    records = []
    for row in rows:
        kind, source = venue_fields(row)
        fields = [("TY", kind), ("ID", row["id"])]
        if row["authors"] != "[No authors listed]":
            fields.extend(("AU", ris_author(name.strip())) for name in row["authors"].split(";"))
        fields.extend([("PY", row["year"]), ("TI", row["title"])])
        fields.extend(source)
        if row["url"].startswith(DOI):
            fields.append(("DO", unquote(row["url"][len(DOI):])))
        if row["url"] != "-":
            fields.append(("UR", row["url"]))
        if row["id"] in ALSO:
            fields.append(("UR", ALSO[row["id"]]))
        fields.append(("N1", row["level"] + " | " + row["locator"]))
        for key in related(row["id"]):
            rec = next(r for r in rows if r["id"] == key)
            fields.append(("N1", key + " | " + rec["url"]))
        lines = [f"{tag}  - {value}" for tag, value in fields if value]
        records.append("\n".join(lines + ["ER  -"]))
    return "\n\n".join(records) + "\n"


def build(folder, check):
    rows = read_sources(folder)
    outputs = {"CATALOGUE.md": catalogue(rows, read_review(folder, rows)), "references.ris": ris(rows)}
    stale = []
    for name, content in outputs.items():
        path = folder / name
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.write_bytes(content.encode("utf-8"))
    if stale:
        raise ValueError("missing or outdated: " + ", ".join(stale))
    print(f"{len(rows)} records, {len(outputs)} files {'checked' if check else 'written'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    try:
        build(ROOT, args.check)
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
