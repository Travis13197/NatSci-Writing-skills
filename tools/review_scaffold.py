#!/usr/bin/env python3
"""Scaffold a Nature-style review from a manuscript, or a task table from comments.

Two modes:
  --manuscript FILE   detect the paper's fingerprint, choose the reviewer set,
                      and print a review scaffold (roles, per-axis prompts,
                      empty task table)
  --comments FILE     parse numbered reviewer comments, assign an axis and a
                      default severity, and print a revision task table

The taxonomy, the reviewer-set mapping and the defaults come from
references/peer-review-and-response.md. This tool only scaffolds; the reviewer
writes the points.
"""
import argparse
import os
import re
import sys

AXES = [
    ("experimental-design", r"control|replicat|mouse|cell line|in vivo|in vitro|dose|time point|n =|n="),
    ("figures-and-tables", r"figure|fig\.|panel|axis|legend|caption|table"),
    ("claim-moderation", r"overstat|unsupported|claim|conclusion|stronger than|generaliz|generalis"),
    ("novelty-significance", r"novel|new|first|significance|advance|prior work|already reported"),
    ("reproducibility", r"code|data availability|protocol|version|seed|reproduc|accession"),
    ("writing-clarity", r"unclear|verbose|wording|grammar|structure|readab|typo"),
    ("data-resource-quality", r"annotation|database|metadata|completeness|resource|deposit"),
    ("statistical-rigor", r"power|p value|p-value|multiple comparison|correction|statistic|confidence interval|n =|sample size|n is not|not reported"),
    ("clinical-validity", r"cohort|patient|trial|endpoint|clinical|diagnos|prognos"),
    ("mechanism-evidence", r"mechanism|rescue|causal|pathway|knock|inhibit|binding"),
    ("mechanistic-vs-correlative", r"correlat|causation|causal|associat"),
    ("ethical-governance", r"ethic|irb|approval|consent|biosafety|dual use"),
]

METHOD_KEYWORDS = {
    "wet-lab": r"crispr|knockout|knockdown|western|immunoprecip|mouse|mice|cell culture|flow cytometr",
    "omics": r"rna-seq|scrna|single-cell|proteom|transcriptom|metabolom|atac",
    "ML": r"machine learning|neural network|transformer|training set|benchmark|accuracy|f1|model",
    "clinical": r"cohort|patients|trial|participants|diagnos|prognos|hazard ratio",
    "imaging": r"mri|ct scan|microscop|fluorescence imag|histolog",
    "simulation": r"molecular dynamics|simulation|docking|monte carlo|finite element",
    "data-resource": r"database|annotation|repository|accession|schema|ontology",
    "review-theory": r"perspective|review|we argue|framework|theory",
}

REVIEWER_SETS = {
    "wet-lab": (3, ["mechanism", "experimental design", "figures"]),
    "clinical+ML": (5, ["clinical validity", "machine learning", "statistics", "ethics", "figures"]),
    "observation+theory": (3, ["mechanism", "statistics", "writing"]),
    "data+tool": (4, ["data quality", "reproducibility", "experimental design", "figures"]),
    "review": (2, ["novelty and significance", "writing clarity"]),
    "mixed": (4, ["mechanism", "statistics", "data quality", "figures"]),
}


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def classify_axis(text):
    low = text.lower()
    for axis, pat in AXES:
        if re.search(pat, low):
            return axis
    return "claim-moderation"


def detect_families(text):
    low = text.lower()
    found = [name for name, pat in METHOD_KEYWORDS.items() if re.search(pat, low)]
    return found or ["unspecified"]


def pick_set(families):
    if "review-theory" in families and len(families) == 1:
        return "review"
    if "clinical" in families and "ML" in families:
        return "clinical+ML"
    if "data-resource" in families:
        return "data+tool"
    if "simulation" in families or "review-theory" in families:
        return "observation+theory"
    if len(families) == 1 and families[0] == "wet-lab":
        return "wet-lab"
    if len(families) == 1:
        return "wet-lab" if families[0] in ("wet-lab", "omics", "imaging") else "mixed"
    return "mixed"


def scaffold(manuscript, lang="en"):
    text = read(manuscript)
    families = detect_families(text)
    key = pick_set(families)
    n, roles = REVIEWER_SETS[key]
    out = []
    out.append("# Review scaffold: " + os.path.basename(manuscript))
    out.append("")
    out.append("Detected method families: " + ", ".join(families))
    out.append("Fingerprint: " + key + " -> " + str(n) + " reviewers (" + ", ".join(roles) + ")")
    out.append("")
    for i, role in enumerate(roles):
        letter = chr(ord("A") + i)
        out.append("## Reviewer " + letter + " - " + role)
        out.append("")
        out.append("### Overall")
        out.append("")
        out.append("<strength first, then the decisive reservation>")
        out.append("")
        out.append("### Major points")
        out.append("")
        out.append("1. <concern> ***<section / figure / panel>***")
        out.append("")
        out.append("### Minor points")
        out.append("")
        out.append("1. <concern> ***<location>***")
        out.append("")
        out.append("**Confidence:** <high | medium | low>")
        out.append("")
    out.append("## Synthesis")
    out.append("")
    out.append("| Concern | Raised by | Axis | Severity |")
    out.append("|---|---|---|---|")
    for axis, _ in AXES[:4]:
        out.append("| <shared concern> | <A, B> | " + axis + " | <major | minor-major | minor> |")
    out.append("")
    out.append("## Revision task table")
    out.append("")
    out.append("| Id | Reviewer | Concern | Strategy | Status | Required input | Expected output | Blocks reply |")
    out.append("|---|---|---|---|---|---|---|---|")
    out.append("| T1 | | | | | | | |")
    return "\n".join(out) + "\n"


def matrix(comments):
    text = read(comments)
    items = [l.strip() for l in text.splitlines() if l.strip()]
    out = ["# Revision task table", "",
           "| Id | Reviewer | Concern | Axis | Strategy | Status | Required input | Expected output | Blocks reply |",
           "|---|---|---|---|---|---|---|---|---|"]
    for i, item in enumerate(items, 1):
        cleaned = re.sub(r"^(\d+[.)]|[-*])\s*", "", item)
        axis = classify_axis(cleaned)
        out.append("| T" + str(i) + " | | " + cleaned.replace("|", "/")[:120] + " | " + axis + " | | TODO_TEXT | | | no |")
    out += ["", "Fill Strategy, Status and locations; DONE requires a visible change in the manuscript."]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Scaffold a review or a revision task table")
    ap.add_argument("--manuscript", default=None)
    ap.add_argument("--comments", default=None)
    ap.add_argument("--lang", default="en", choices=["en", "zh"])
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.manuscript:
        text = scaffold(args.manuscript, args.lang)
    elif args.comments:
        text = matrix(args.comments)
    else:
        ap.print_help()
        return 2
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("wrote " + args.out)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
