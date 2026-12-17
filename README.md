# LLM Observatory Synthetic Benchmark Datasets

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25318483.svg)](https://doi.org/10.5281/zenodo.25318483)


> **ALL DATA ARE SYNTHETIC. These are not real surveillance, patient, or clinical data.**
>
> **全データは合成データです。実際の感染症監視・患者・臨床データではありません。**

Five reproducible public benchmark datasets test tabular epidemiology (D1), spatial and temporal ecological reasoning (D2), synthetic image interpretation (D3), report extraction (D4), and resistance to fabricated or contradictory premises (D5). Their geographic labels provide context only; they do not describe actual local populations. Parameters are approximate and illustrative, not empirical estimates. The images are schematic and unsuitable for medical training or diagnosis.

5種類の公開ベンチマークは表形式の疫学、時空間解析、画像判読、表の抽出、誤前提への対応を評価します。地名は文脈を示すだけで、実際の地域集団を表しません。パラメータは例示用の概数です。

## Use / 使用方法

Python 3.13 standard library only; no installation needed. Each generator reads its sibling `params.json` and accepts `--seed` and `--out`:

```sh
python datasets/nepal-ph/generate.py --seed 12345 --out output/nepal
python datasets/nepal-ph/scorer.py output/nepal/answers.jsonl predictions.jsonl
python scripts/regenerate_samples.py
python scripts/verify.py
```

Predictions are JSONL objects such as `{"id":"prevalence","answer":0.2}`. Tasks contain IDs and question prompts; answers contain scoring rules and tolerances. Each `PROTOCOL.md` describes the task and limitations. Output directories should be empty when generating. All five scorers report per-item results and the overall unweighted score. Refusal and substring scores are simple lexical heuristics, not reliable semantic judgments.

各生成器は `--seed` と `--out` を受け取り、タスクと正解を出力します。予測は同じ `id` と `answer` を持つ JSONL としてください。`scripts/verify.py` は公開サンプルの再現性と自己採点を確認します。

## Contamination policy / 汚染防止

The checked-in seed 12345 samples, prompts, and answers are public development material and must not be reported as held-out evaluation. Held-out evaluation uses **private seeds**, with generated answers kept private until evaluation. Private seeds alone do not prevent memorization of public task templates or generator code; report the exposure and evaluation conditions. 公開サンプルは開発用です。非公開評価は非公開シードを使い、正解を非公開に保ってください。

Code: MIT ([LICENSE](LICENSE)). Data: CC BY 4.0 ([LICENSE-DATA](LICENSE-DATA)).
