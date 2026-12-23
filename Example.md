# Writing a paper note

Copy the **contents** of the block below to `papers/<id>.md`, not the surrounding instructions. Replace example values and omit unused sections. Use an author or method slug that remains stable across revisions. The front matter is authoritative; the H1 must reproduce the title. Quote strings that YAML could interpret as numbers, dates or booleans.

```markdown
---
id: replace-with-stable-id
title: "Official Paper Title"
authors: []
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: search
tags: [symbolic-regression, genetic-programming]
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: null
code_url: null
dataset_url: null
---

# Official Paper Title

## 1. Overview

What is the input, what is returned, and what distinguishes the method?

## 2. Research Problem

State the target, allowable operators, input domain and assumptions.

## 3. Main Contributions

Describe the authors' claims and identify the relevant baseline.

## 4. Methodology

### 4.1 Problem Formulation

Distinguish the structure from fitted constants, for example $y_i=f(x_i;\theta)+\epsilon_i$.

### 4.2 Expression Representation

Describe the encoding, normalizations and equivalence relation, if any.

### 4.3 Search or Learning Strategy

Describe proposal, objective, feedback and stopping rules.

### 4.4 Parameter Optimization

Identify the optimizer, initialization, constraints and restarts.

### 4.5 Prior Knowledge and Constraints

Explain what is supplied, learned or checked. Note where constraints may exclude the target.

## 5. Illustrative Example

Label a worked example as adapted from the paper or constructed by the group.

## 6. Theoretical Analysis

Give the theorem number, assumptions, conclusion and limits. Separate any additional derivation.

## 7. Experimental Results

Identify the version, dataset, split, baselines, budget, metric, variability and table or figure.

## 8. Limitations

Separate limitations stated by the authors from your own interpretation.

## 9. Relationship to Other Work

Link adjacent notes and explain one relevant difference.

## 10. Research Notes and Open Questions

Record falsifiable follow-up questions or proposed controls.
```

## Metadata conventions

- Supply an HTTP(S) paper URL and at least one year. Prefer proceedings or a publisher landing page. Use `conference`, `journal` or `workshop` with a publication year. Spell out the workshop in the venue. For `preprint`, supply the first posting year; for `submission`, add `submission_year` if needed. Neither implies acceptance.
- List authors in publication order. Use `[]` when unavailable. Record a bare publication DOI, a quoted versionless arXiv number and the latest verified **preprint revision** as `"YYYY-MM-DD"` or `null`. Do not use an arXiv DOI as a second publication.
- Choose a [primary topic](README.md#taxonomy) and one type: `method`, `benchmark`, `survey`, `theory`, `analysis` or `software`. Use lowercase hyphenated tags. Record explicit LLM roles such as `generator`, `prior`, `agent`, `judge` or `evaluated-system`; retrieval or a Transformer alone is insufficient.
- Use separate URLs for implementation and data. Optional fields: `project_url` (project page), `source_url` (paper materials) and `pretraining_url` (upstream training). Use `null` for unverified links. No placeholder hosts.
- Reference an existing figure with `![Description](../images/file.png)`. Credit the source, version, figure number and adaptations. For a group diagram, say so. Verify reuse terms.
- Use GitHub math delimiters `$...$` and `$$...$$`. State domains, especially for inverses, division, logarithms and radicals.

## Alternative outlines

Replace the method outline rather than filling irrelevant sections.

| Type | Suggested sections | Critical checks |
| --- | --- | --- |
| Benchmark | Scope → Construction → Splits → Evaluation → Baselines → Findings → Threats to validity | Leakage, test isolation, denominators, seeds, judge calibration, symbolic vs numerical criteria |
| Survey | Scope → Inclusion criteria → Taxonomy → Evidence synthesis → Gaps → Reading notes | Search dates, coverage bias, whether comparisons use common settings |
| Theory | Definitions → Assumptions → Main result → Proof outline → Counterexamples → Implications | Quantifiers, domains, complexity model, what is not proved |
| Analysis or software | Question → Design or interface → Evidence → Failure cases → Reproduction notes | Versions, dependencies, computational costs, applicability |
