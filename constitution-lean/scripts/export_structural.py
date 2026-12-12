"""Export English structural supervision with article-disjoint evaluation."""
import hashlib
import json
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from import_source import extract

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
DATA = ROOT / "data"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build():
    manifest = json.loads((DATA / "source-manifest.json").read_text())
    pdf = DATA / "source/constitution-en.pdf"
    if digest(pdf.read_bytes()) != manifest["sha256"]:
        raise ValueError("Edition PDF hash mismatch")
    text = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
    articles, _ = extract(text)
    part_pages = {}
    for page, page_text in enumerate(text.split("\f"), 1):
        for heading in re.finditer(r"(?m)^ *Part- *(\d+) *$", page_text):
            part_pages[int(heading[1])] = page
    stored = list(map(json.loads, (DATA / "articles.en.jsonl").read_text().splitlines()))
    if articles != stored:
        raise ValueError("Index differs from pinned PDF extraction")

    # Reserve complete articles. Keep the published flag demonstration in training.
    ordered = sorted((a["article"] for a in articles if a["article"] != 8),
                     key=lambda n: digest(f"np-structure-v1/{n}".encode()))
    heldout = set(ordered[:62])
    rows = {"train": [], "heldout": []}
    proofs = ["import NepalConstitution.References", "open NepalConstitution",
              "set_option maxRecDepth 10000"]
    for article in articles:
        n, part = article["article"], article["part"]
        body = " ".join(article["text_en"].split())
        split = "heldout" if n in heldout else "train"

        def add(task, suffix, prompt, answer, proposition, span):
            name = f"struct_{n}_{suffix}"
            proofs.append(f"theorem {name} : {proposition} := by decide +kernel")
            start, end = span
            rows[split].append(dict(id=name, task=task, split=split, language="en",
                instrument="np.const.2072", edition=manifest["id"], article=n,
                prompt=prompt, answer=answer, lean_statement=proposition,
                source_url=manifest["url"], pdf_sha256=manifest["sha256"],
                part_heading_page=part_pages[part], article_pages=[article["pdf_page_start"], article["pdf_page_end"]],
                normalized_article_span=[start,end], quote=body[start:end],
                normalized_article_sha256=digest(body.encode())))

        add("article_part", "part", f"Which part contains Article {n} in this edition?",
            f"Part {part}", f"(articles.find? (fun a => a.number == {n})).map ArticleRecord.part = some {part}",
            (0, body.index(".")+1))
        seen = set()
        for match in re.finditer(r"\b(Article|Schedule)[- ]+(\d+)\b", body):
            kind, target = match[1], int(match[2])
            if (kind, target) in seen:
                continue
            seen.add((kind, target))
            start, end = match.span()
            context = body[max(0,start-70):start] + "[…]" + body[end:end+70]
            edge = f"({n}, {str(kind == 'Article').lower()}, {target})"
            add("citation_completion", f"{kind}_{target}",
                f"Restore the missing citation from Article {n}: {context}", match[0],
                f"referenceCandidates.contains {edge} && referenceResolves {edge} = true",
                (start,end))

    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "StructuralFacts.lean"
        path.write_text("\n".join(proofs)+"\n")
        subprocess.run(["scripts/lake.sh","build"], cwd=ROOT, check=True)
        subprocess.run(["scripts/lake.sh","env","lean",str(path)], cwd=ROOT, check=True)
        subprocess.run(["scripts/lake.sh","env","lean","examples/FlagReference.lean"], cwd=ROOT, check=True)
        counts = {s:len(batch) for s,batch in rows.items()}
        if counts["train"] < 200 or not counts["heldout"]:
            raise ValueError("Insufficient structural examples")
        for split,batch in rows.items():
            (OUT/f"structural.{split}.jsonl").write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in batch))
        (OUT/path.name).write_bytes(path.read_bytes())
        summary = dict(counts, train_articles=len(articles)-len(heldout), heldout_articles=len(heldout),
                       edition=manifest["id"], proof_sha256=digest(path.read_bytes()))
        (OUT/"structural-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
        return summary


if __name__ == "__main__":
    print(build())
