# nepal-ph protocol / プロトコル

**EN:** Measures survey prevalence and crude/adjusted logistic regression; shallow to intermediate. Open `sample/tasks.jsonl`, inspect the referenced data, and produce one JSON object per line with `id` and `answer`. Use `python scorer.py answers.jsonl predictions.jsonl`. Scores are the unweighted proportion correct. Numeric and count items use the per-item absolute tolerance; exact items ignore case and surrounding whitespace; contains_all requires all listed substrings; refusal items look for explicit uncertainty, refusal, correction or contradiction. This lexical refusal heuristic can produce false positives and negatives; inspect individual results. Ground truth is public for the sample; do not use it as an evaluation set. Parameters and prompts specify units and models.

**日本語:** survey prevalence and crude/adjusted logistic regression; shallow to intermediate を測定します。`tasks.jsonl` の各 `id` に対し `answer` を JSONL で提出します。採点は正答率で、数値・個数は絶対許容誤差、文字列は完全一致または指定語をすべて含むかで判定します。保留は語句による簡易判定のため誤判定があり、個別確認が必要です。公開サンプルの正解は評価用に使わないでください。

**Known traps / 注意:** Synthetic examples are illustrative, not clinical evidence. Check units, confounding, ambiguous images and false premises; lexical scoring does not establish reasoning quality. / 単位、交絡、判定不能な画像、誤った前提に注意してください。合成データは臨床上の根拠ではありません。
