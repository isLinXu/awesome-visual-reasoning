---
configs:
- config_name: papers
  data_files:
  - split: train
    path: data/papers.jsonl
  default: true
- config_name: paper_lists
  data_files:
  - split: train
    path: data/paper_lists.jsonl
- config_name: repos
  data_files:
  - split: train
    path: data/repos.jsonl
- config_name: repo_star_history
  data_files:
  - split: train
    path: data/repo_star_history.jsonl
- config_name: stats
  data_files:
  - split: train
    path: data/stats.jsonl
license: mit
language:
- en
pretty_name: Awesome Visual Reasoning Corpus
size_categories:
- "1K<n<10K"
task_categories:
- other
tags:
- visual-reasoning
- multimodal-reasoning
- literature-corpus
- awesome-list
- arxiv
- datasets
---

# Awesome Visual Reasoning Corpus

Machine-readable companion corpus for **Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap**.

- **Paper:** [Hugging Face Papers page](https://huggingface.co/papers/2612.20089) · [arXiv:2612.20089](https://arxiv.org/abs/2612.20089)
- **Source repository:** [isLinXu/awesome-visual-reasoning](https://github.com/isLinXu/awesome-visual-reasoning)
- **Update mechanism:** the source repo runs a daily GitHub Actions pipeline over arXiv, Hugging Face Daily Papers, and GitHub; this dataset is regenerated and synced from the canonical `data/*.json` files.

Snapshot generated at `{{GENERATED_AT}}` from source data last updated `{{SOURCE_UPDATED}}`: **{{PAPERS_TOTAL}} papers** in the canonical corpus, **{{PAPER_LIST_ROWS}}** curated track/topic-list rows (authors + contribution notes), **{{REPOS_TOTAL}} repositories**, and **{{HISTORY_ROWS}}** daily star-history observations.

## Configs

| Config | Rows | Description |
| --- | ---: | --- |
| `papers` | {{PAPERS_TOTAL}} | One row per arXiv paper in the canonical corpus: title, date, URL, taxonomy categories, cross-cutting topics, score, primary arXiv category, first-seen date. |
| `paper_lists` | {{PAPER_LIST_ROWS}} | Every row of the six curated track tables (classics + latest-paper lists) and cross-cutting topic tables (e.g. `visual-opd`), including authors, subtype tags, and contribution notes. |
| `repos` | {{REPOS_TOTAL}} | One row per tracked GitHub repository: metadata, stars/forks, topics, taxonomy categories, 7/30-day star deltas, velocity. |
| `repo_star_history` | {{HISTORY_ROWS}} | Long-form daily star snapshots (`full_name`, `date`, `stars`) for time-series analysis. |
| `stats` | {{STATS_ROWS}} | Point-in-time global counts plus per-category and per-topic paper counts and doc-row counts. |

## Loading

```python
from datasets import load_dataset

papers = load_dataset("gatilin/awesome-visual-reasoning", "papers", split="train")
paper_lists = load_dataset("gatilin/awesome-visual-reasoning", "paper_lists", split="train")
repos = load_dataset("gatilin/awesome-visual-reasoning", "repos", split="train")
history = load_dataset("gatilin/awesome-visual-reasoning", "repo_star_history", split="train")
stats = load_dataset("gatilin/awesome-visual-reasoning", "stats", split="train")
```

All configs ship as UTF-8 JSON Lines with a single `train` split, so they also load directly with `pandas.read_json(..., lines=True)`.

## Fields

- `papers`: `arxiv_id`, `title`, `published`, `url`, `categories`, `topics`, `primary_category`, `score`, `first_seen`, `source_updated`.
- `paper_lists`: `category`, `category_name`, `table` (`classics` or `papers`), `date`, `title`, `authors`, `summary`, `arxiv_id`, `url`, `primary_category`, `code_url`, `source_file`, `topics`, `subtype`.
- `repos`: `full_name`, `owner`, `name`, `url`, `description`, `stars`, `forks`, `language`, `topics`, `categories`, `pushed_at`, `created_at`, `archived`, `first_seen`, `last_seen`, `delta_7d`, `delta_30d`, `is_new`, `velocity`, `history_days`, `source_updated`.
- `repo_star_history`: `full_name`, `date`, `stars`, `source_updated`.
- `stats`: `scope` (`global`, `category`, or `topic`), `key`, `name`, `value`, `papers`, `papers_last_30d`, `papers_new_7d`, `rows_in_doc`, `source_updated`.

`categories` follows the six-track taxonomy in `config/taxonomy.yml`: latent visual reasoning, agentic vision, video reasoning, multimodal reasoning, efficient visual reasoning, and vision-jev. `topics` captures lossless cross-cutting multi-label views (currently `visual-opd`); topic-only papers keep `categories: []` so the six primary track counts remain unchanged.

## Caveats

- `score` is an ingestion-time heuristic from the source pipeline, not a peer-reviewed quality label.
- Star history begins at each repository's `first_seen` date; it is not the full GitHub history.
- `stats` is a snapshot at generation time and may differ slightly from a live recount of the other configs.
- The Markdown docs intentionally cap displayed rows per track (200 for several tracks); the `papers` config contains the full corpus, not just the displayed rows.

## License and citation

The corpus files are released under the MIT License of the [source repository](https://github.com/isLinXu/awesome-visual-reasoning/blob/main/LICENSE).

```bibtex
@article{lin2026visualreasoning,
  title         = {Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap},
  author        = {Xu Lin and Zhifeng Shen and Weifu Fu and Jinlong Peng and Zixu Wang and Zehai Niu and Yanfei Zhang and Ming Ma and Ruilin Yao and Haoran Xu and Zixiang Wang and Chonghan Liu and Yunhang Shen and Xiawu Zheng and Yong Liu},
  journal       = {arXiv preprint arXiv:2612.20089},
  year          = {2026},
  eprint        = {2612.20089},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV},
  url           = {https://arxiv.org/abs/2612.20089}
}
```
