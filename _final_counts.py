# -*- coding: utf-8 -*-
"""Final counts for the revised Letter (v6): run after _audit_sentlevel.py.

Inputs (same folder): coding_sentlevel.json, coding_adjudication_46.tsv
Prints: 212 records -> 2 corrigenda -> 210 reports -> 167 coded; strict / permissive / adjudicated tiers.
"""
import json, csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "coding_sentlevel.json"), encoding="utf-8"))["records"]
ADJ = list(csv.DictReader(open(os.path.join(HERE, "coding_adjudication_46.tsv"), encoding="utf-8"), delimiter="\t"))
adj = {r["pmcid"]: int(r["tier_after_adjudication"]) for r in ADJ}

recs = [r for r in D if not r.get("corrigendum")]
n = len(recs)
print("coded records in file:", len(D), "| corrigenda:", len(D) - n, "| coded reports:", n)

flux = [r for r in recs if r["flux"]]
t2_strict = [r for r in recs if r["tier2_sentlevel"] and not r["flux"]]
t1_strict = n - len(t2_strict) - len(flux)
print("STRICT       tier1=%d (%.1f%%)  tier2=%d (%.1f%%)  tier3=%d (%.1f%%)" % (
    t1_strict, 100*t1_strict/n, len(t2_strict), 100*len(t2_strict)/n, len(flux), 100*len(flux)/n))

wet = [r for r in recs if r.get("wetlab_doclevel")]
t1_perm = n - len(wet)
t2_perm = len(wet) - len(flux)
print("PERMISSIVE   tier1=%d (%.1f%%)  tier2=%d (%.1f%%)  tier3=%d (%.1f%%)" % (
    t1_perm, 100*t1_perm/n, t2_perm, 100*t2_perm/n, len(flux), 100*len(flux)/n))

t1_adj = t2_adj = 0
for r in recs:
    if r["flux"]:
        continue
    if r["tier2_sentlevel"] or adj.get(r["pmcid"]) == 2:
        t2_adj += 1
    else:
        t1_adj += 1
print("ADJUDICATED  tier1=%d (%.1f%%)  tier2=%d (%.1f%%)  tier3=%d (%.1f%%)" % (
    t1_adj, 100*t1_adj/n, t2_adj, 100*t2_adj/n, len(flux), 100*len(flux)/n))
print("adjudicated 46 -> tier2:", sum(1 for v in adj.values() if v == 2),
      "| tier1:", sum(1 for v in adj.values() if v == 1))
