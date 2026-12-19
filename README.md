# A31 — Data and code archive / 数据与代码归档

**Correspondence / 对应稿件**
Autophagy-related prognostic signatures report gene expression, not autophagic flux: 167 coded reports from a census of 212

**Repository / 仓库**: https://github.com/lmxch00/Autophagy (public; first published 26 October 2026, revised 19 December 2026) · **Archived copy / 归档副本**: https://doi.org/10.17605/OSF.IO/9SRG3 (OSF; version of 19 December 2026)
**Target journal / 目标期刊**: Autophagy (Taylor & Francis)
**Version / 版本**: 2.0, 2026-12-19 (revises the 26 October 2026 archive)
**Author · contact / 作者 · 联系方式**: Bing Zhang, Department of Oncology, Tangshan People's Hospital, Tangshan, Hebei, China · yanjiu12@126.com · ORCID 0000-0003-1062-4207

---

## 1 Purpose / 用途

**EN** — This archive accompanies the Letter to the Editor named above. It holds the search output, the two coding rules, the adjudication of the discordant reports, the validation sample, and the scripts that generate every count reported in Table 1 and in the text, so that each figure can be recomputed rather than taken on trust.

**中文** — 本归档对应上述致编辑信。内含检索输出、两套编码规则、歧义报告的人工裁定、验证样本与生成脚本；正文与表 1 的每一个数字都可由本包复算。

---

## 2 Contents / 内容

| File / 文件 | Content / 内容 |
|---|---|
| `corpus_clean.json` | The 212 eligible records as returned by the search (PMID, PMCID, DOI, title, year, journal, publication type). **Abstracts are deliberately not included** — see §3. / 检索返回的 212 条合格记录（**摘要不含**，见 §3）。 |
| `coding_clean.json` | Per-record document-level coding for the 180 reports with a PMCID: whether a wet-laboratory readout is present, whether a flux-discriminating experiment is present, and the sentence-level candidates for the claim layer (n_claim, claims). Reports whose publisher XML embeds peer-review material (review_file) and two corrigenda (corrigendum) are flagged. / 180 条有 PMCID 记录的文档级编码：湿实验读数、通量判别实验、主张层句子级候选；评审档案（review_file）与两篇更正声明（corrigendum）有标记。 |
| `coding_sentlevel.json` | Per-record sentence-level (strict) coding for the 169 codable records: `tier2_sentlevel` (marker and method in the same sentence), `wetlab_doclevel` (permissive rule), `flux`, `tandem`, the matched sentences (`mm_snip`, `flux_snip`, `tandem_snip`), and the `corrigendum` flag. / 169 条可编码记录的句级严格编码：`tier2_sentlevel`（严格）、`wetlab_doclevel`（宽松）、`flux`、`tandem`、命中句，以及 `corrigendum` 标记。 |
| `coding_adjudication_46.tsv` | The 46 reports on which the strict and permissive rules disagree, read individually: PMID/PMCID, year, journal, `tier_after_adjudication` (2 or 1), and the reason in one line. / 严格与宽松规则不一致的 46 篇，逐篇人读后给出 tier 与一句理由。 |
| `validation_random30.tsv` | Random sample of 30 reports read by hand (seed 20261219): automated strict tier vs. final tier; one report was misplaced by the automated rule (PMC8184684) and moved to tier 2 on reading. / 随机 30 篇人工验证表（seed 20261219）：自动 strict tier vs 最终 tier。 |
| `_audit_clean.py` | Search and document-level coding script, including the query. / 检索与文档级编码脚本（含检索式）。 |
| `_audit_sentlevel.py` | Sentence-level (strict) coding script. / 句级严格编码脚本。 |
| `_final_counts.py` | Reads `coding_sentlevel.json` + `coding_adjudication_46.tsv` and prints the final counts of Table 1 (167 coded reports; strict, permissive and adjudicated tiers). / 由本包文件直接打印表 1 的最终计数。 |
| `make_public_release.py` | Regenerates the published corpus from the full local file by removing the abstracts. / 由本地完整文件生成公开版语料（剔除摘要）。 |
| `Supplementary_Tables_S1_S2.xlsx` | Supplementary Table S1 (all 167 coded reports with tier, quoted evidence, adjudication flag and the 12 claim sentences) and S2 (the 7 flux-discriminating reports). / 补充表 S1、S2（同投稿件）。 |
| `SHA256SUMS.txt` | SHA-256 of every file in this archive. / 本包逐文件 SHA-256。 |
| `LICENSE` | CC BY 4.0. |
| `CITATION.cff` | Citation metadata. |
| `README.md` | This file. |

**Quoted text / 引文说明**: the coding files and Supplementary Table S1 contain short quoted sentences, each attached to the PMID of the source report, as the evidence for each tier assignment.

---

## 3 Why the abstracts are not here / 为什么不含摘要

**EN** — The abstracts obtained from PubMed and Europe PMC are publisher-copyrighted text. Republishing them in bulk inside a public repository is a rights problem, and it is not necessary: the corpus is fully defined by the query below together with the bibliographic fields retained per record. The full local file, with abstracts, is retained by the author and can be supplied on request.

**中文** — 自 PubMed 与 Europe PMC 取得的摘要属出版商版权文本，批量再分发存在权利风险且无必要：语料由检索式与每条记录保留的题录字段完全界定。含摘要的完整本地文件由作者保留，可按请求提供。

---

## 4 Reproduction / 复现

**EN** — Run `_audit_clean.py` (about 2 minutes; retrieves the full text of 180 reports), then `_audit_sentlevel.py` (about 1 minute), then `_final_counts.py` (instant, no network). `_audit_clean.py` regenerates `corpus_clean.json` **with** abstracts; run `make_public_release.py` afterwards to return the published copy to its abstract-free form. `_final_counts.py` prints, for the 167 coded reports: strict 151 / 9 / 7, permissive 105 / 55 / 7, adjudicated 137 / 23 / 7 (tier 1 / tier 2 / tier 3).

**中文** — 依次运行 `_audit_clean.py`（约 2 分钟，取 180 篇全文）→ `_audit_sentlevel.py`（约 1 分钟）→ `_final_counts.py`（即时，不需联网）。`_audit_clean.py` 生成的 `corpus_clean.json` 含摘要，随后运行 `make_public_release.py` 还原为不含摘要的公开版。`_final_counts.py` 打印 167 篇的最终分层：strict 151/9/7、permissive 105/55/7、adjudicated 137/23/7。

**Query used / 所用检索式** (Europe PMC, run 26 October 2026):

```
SRC:MED AND (TITLE:"autophagy-related" OR TITLE:"autophagy related")
AND (TITLE:prognostic OR TITLE:signature OR TITLE:"risk score" OR TITLE:"risk model"
     OR TITLE:"risk signature" OR TITLE:"risk stratification")
AND (FIRST_PDATE:[2021-01-01 TO 2026-10-26]) NOT PUB_TYPE:"review"
```

---

## 5 Environment / 运行环境

**EN** — Python 3.9 or later (tested on 3.13). Standard library only: no third-party packages are required for the three coding scripts and `_final_counts.py`. Network access to the Europe PMC REST service is required for the two coding scripts. (`Supplementary_Tables_S1_S2.xlsx` is a spreadsheet, not required by the scripts.)

**中文** — Python 3.9 及以上（实测 3.13）；三个编码/计数脚本仅用标准库（`_final_counts.py` 另需无网络）；两个编码脚本需访问 Europe PMC REST。

---

## 6 What the numbers mean / 计数口径

**EN** — The query returned 212 records. Two were corrigenda of reports already in the set and were removed, leaving 210 reports; full text was available for 178 and 167 were coded (43 uncoded: 32 no full text, 7 unparseable, 4 embedded peer-review files). Reports were placed in three tiers: (1) no autophagy marker measured at the protein or ultrastructural level; (2) marker measured but without a lysosomal inhibitor or tandem reporter, so direction cannot be inferred; (3) flux-discriminating. Each report was coded twice — strict (marker and method in the same sentence) and permissive (anywhere in the document). On the 46 reports where the two rules disagree the report was read individually: 14 had measured a marker and moved to tier 2, 32 stayed in tier 1.

| | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Strict (n = 167) | 151 (90.4%) | 9 (5.4%) | 7 (4.2%) |
| Permissive (n = 167) | 105 (62.9%) | 55 (32.9%) | 7 (4.2%) |
| Adjudicated (n = 167) | 137 (82.0%) | 23 (13.8%) | 7 (4.2%) |

**中文** — 检索返回 212 条；2 篇为已在集合内的更正声明，剔除后 210 篇报告；178 篇可取得全文，167 篇完成编码（未编码 43 篇＝无全文 32、不可解析 7、夹带评审档案 4）。三层定义同上；严格/宽松两套规则在 46 篇上不一致，逐篇人读后 14 篇升 tier 2、32 篇留 tier 1。数字见上表。

**What changed at the 19 December 2026 revision** — (i) the regular expressions were corrected to accept non-ASCII dashes and an alternative tandem-reporter word order; this added PMID 41902657 (tandem mCherry–GFP–LC3B) to the flux tier (6 → 7); (ii) two corrigenda (PMC9289723, PMC9641375) were removed from the census (169 → 167 coded); (iii) the 46 discordant reports were read and adjudicated (14 → tier 2); (iv) manual verification of the 16 sentence-level claim candidates removed 4 strings (2 keyword-metadata strings, 2 reference-list entries), leaving 12 reports that describe the score itself as a measure of autophagy activity or level (10 with no flux measurement); (v) a random sample of 30 reports was read by hand (29 codable; the automated strict rule misplaced 1 of the 30).

---

## 7 Known limitations / 已知限制

**EN**

1. All coding and the adjudication were performed by a single coder. No second coder was available. What is offered instead is the agreement between the two coding rules, the individual reading of all 46 discordant reports, a hand-read random sample of 30, and the per-record output.
2. Full text was obtainable only for the 178 reports that Europe PMC serves. The 32 without full text are not a random subset.
3. A readout described only in a supplementary file would be missed; the flux tier is therefore a lower bound.
4. Seven of the 14 adjudicated assignments rest on Human Protein Atlas staining (counted as a protein-level measurement); excluding them leaves 144 (86.2%) tier 1, 16 (9.6%) tier 2 and 7 (4.2%) tier 3.
5. The wider marker list used in the adjudication (LC3/GABARAP family, SQSTM1/p62, BECN1, ATG proteins, autophagosomes) was also applied outside the 46 reports; it returned no further candidates.

**中文**

1. 全部编码与裁定由单一编码者完成，无第二编码者；替代给出的是两套规则一致性、46 篇逐篇人读、随机 30 篇人读与逐条输出。
2. 仅 Europe PMC 可提供的 178 篇取得全文；无全文的 32 篇非随机缺失。
3. 仅见补充材料的读数会被漏检；flux 层是下界。
4. 14 篇裁定中有 7 篇依据 Human Protein Atlas 染色（计为蛋白层测量）；剔除后 144 / 16 / 7。
5. 裁定所用较宽的标志物词表（LC3/GABARAP、SQSTM1/p62、BECN1、ATG、自噬体）在 46 篇之外回扫，无新增候选。

---

## 8 Publication status / 发布状态

**EN** — The GitHub repository went live on 26 October 2026; this version (2.0) was uploaded on 19 December 2026 together with the revised manuscript. The OSF record (https://doi.org/10.17605/OSF.IO/9SRG3) was updated on the same date. `SHA256SUMS.txt` lists the SHA-256 of every file in this package; each uploaded file was verified against this list.

**中文** — GitHub 仓库 2026 年 10 月 26 日上线；本版（2.0）于 2026 年 12 月 19 日随修订稿上传，OSF 记录同日更新。`SHA256SUMS.txt` 载有本包逐文件 SHA-256，上传后已逐一核对。

---

## 9 Licence / 许可

**EN** — This archive is released under **CC BY 4.0** (see `LICENSE`). Attribution is required; no additional restrictions apply.

**中文** — 本归档以 CC BY 4.0 授权（见 `LICENSE`）：须署名，无附加限制。

---

## 10 Citing this archive / 如何引用

**EN**

> Zhang B. Data and code archive for "Autophagy-related prognostic signatures report gene expression, not autophagic flux: 167 coded reports from a census of 212" [Data set]. OSF; 19 December 2026. https://doi.org/10.17605/OSF.IO/9SRG3
> Live repository: https://github.com/lmxch00/Autophagy

**中文** — 论文中请以 DOI 为准（上）。GitHub 为可持续浏览的现行版。
