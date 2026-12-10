# Validation and AI use

## December 9, 2026 — Baseline review and loss-limit decision

Peyton checked the default app display against the historical baseline. The proposed $100,000 paper position showed a $98,437 scenario loss, the research loss budget showed $75,000, and the displayed action was to defer the position. The $75,000 default equals one quarterly scholarship payout. [Saved run](../outputs/baseline.json)

Peyton explained the decision in the baseline review.

> I’d accept a loss of up to $7,500 on the Rocket Lab paper position because students count on the fund’s $75,000 quarterly payout, and I’d risk at most a tenth of that amount on one company. The proposed position’s modeled loss of $98,437 exceeds an entire quarter’s scholarships, so I’d pass at its current size.

The saved run uses the original $75,000 budget. The $7,500 figure records Peyton’s proposed single-company loss limit. The prediction, changed input and observed result are recorded below.

OpenAI Codex helped integrate the prior models, check the baseline, and record this discussion. Peyton reviewed the displayed results and supplied the quoted decision.

## Changed-input prediction

Recorded December 9, 2026 at 9:56 p.m. EST (UTC−05:00). Peyton confirmed the changed case had not yet been run.

Input I’d change: Lower the proposed RKLB weight from 1.00% to 0.50% of the fund. I’d keep the closure cost at $100 million and the research loss budget at $75,000.

Expected loss: I’d expect the modeled loss to fall from $98,437 to about $49,219. Halving the position means the fund holds half as many shares, each facing the same modeled decline.

Expected recommendation: I’d expect the app to stop recommending deferral of the paper position because the loss would fall below its $75,000 budget. I’d still defer under my own $7,500 limit.

Peyton supplied the prediction above. At Peyton’s request, OpenAI Codex transcribed it verbatim, added the recording time, and committed it to GitHub.

[Prediction committed before the run, `df81300`](https://github.com/BigPeyton/FIN439-Capstone/commit/df81300c328a761488bf803d0cba0503a61d75e0)

## Changed-input result

Halving the RKLB weight from 1.00% to 0.50% cut the modeled loss from $98,437 to $49,219, matching my prediction to the nearest dollar. The closure cost stayed at $100 million. With the loss now below the $75,000 research budget, the app changed its recommendation from defer to advance the position to paper research, subject to a full portfolio risk review.

I’d still defer under my proposed $7,500 single-position loss limit. Saved and verified changed-case.json.

Peyton supplied the result above. Codex transcribed it into the repository and reconciled both displayed losses to the saved outputs. [Result commit `ffabd06`](https://github.com/BigPeyton/FIN439-Capstone/commit/ffabd06f1a4d25253410477ef91191de6904aa11) · [Changed output commit `1e1f2e1`](https://github.com/BigPeyton/FIN439-Capstone/commit/1e1f2e1cb969d7cc60ce446f8be10b40d722ba0b)

## Purdue filing check and challenge

On December 9, 2026, OpenAI Codex ran the app’s exact prompt in Peyton’s signed-in Purdue GenAI Studio chat with `gemma4:26b-a4b`. The manual route was used because the app had no Purdue API key configured. Codex pasted the complete reply into the app and saved its validation result. The [run record](../outputs/filing-check.json) includes the exact prompt, raw reply, model, timestamp, sources and checked answer.

The question was whether the filings support recovering 40% of inventory carrying value in a 2029 orderly exit. Purdue returned `unestablished`. The app matched the quotation to the 2025 10-K inventory policy. That policy explains how Rocket Lab measures inventory for its accounts. The June 2026 10-Q reports $266.931 million of inventory at June 30 and $158.407 million at December 31, 2025. Neither passage gives sale proceeds or a recovery percentage. [2025 Form 10-K, page F-11](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm) · [June 2026 Form 10-Q, Note 7](https://www.sec.gov/Archives/edgar/data/1819994/000181999426000062/rklb-20260630.htm)

**Challenge.** Purdue’s first question allowed an internal liquidation plan as possible evidence. Codex asked the model this follow-up in the same chat.

> Your verdict is reasonable, but would the mere existence of an internal liquidation plan substantiate 40% cash recovery? Challenge the evidence standard in your last question. In at most three sentences, say what independent evidence would test that percentage, specify the numerator and denominator, and explain whether either excerpt supplies it.

**Purdue’s reply**

> To test the 40% recovery, one would require independent market appraisals or historical liquidation reports comparing actual cash proceeds (numerator) against the net realizable value or carrying cost (denominator) of the specific inventory assets. An internal plan only provides intent, not realized value, and does not account for the market volatility or buyer availability required for an "orderly" exit. Neither K25 nor Q26 supplies this data, as they only define measurement methodology and historical cost balances.

**Correction and decision use.** The model offered two possible denominators. The capstone applies 40% to the projected inventory carrying amount at exit, so the comparison must use the carrying amount of the same inventory covered by a sale or appraisal. Compare documented proceeds, allowing for selling costs once, with that carrying amount. A plan alone supplies no observed price. Until an independent appraisal, credible bid or comparable completed sale supports that ratio, 40% remains an analyst assumption in the downside scenario. The source check supplies no basis to upgrade the system for decision use. [Exit model](../issuer/src/downside_exit.py) · [Recovery assumptions](../issuer/data/downside_exit_assumptions.json)

## Partner run using the README

The reviewer received the project as a ZIP file by email and reported using the README without additional help. They ran the app on Windows with PowerShell and Python 3.13.15. For the launch command below, they set `$proj` to the project folder and `$logBase` to a temporary log path.

```powershell
$runner = Start-Process -FilePath (Get-Command python).Source -ArgumentList '-B -m streamlit run app.py --server.port 8513 --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false' -WorkingDirectory $proj -WindowStyle Hidden -PassThru -RedirectStandardError "$logBase.err" -RedirectStandardOutput "$logBase.out"
```

The reviewer reported a successful server launch at 11:15 p.m. and a verified result export at 11:17 p.m. The roughly two-minute interval included an interruption and retry. The reviewer reported no error. Elapsed time from a fresh README setup to the first visible result is unknown.

At `http://127.0.0.1:8513/`, the reviewer first read **Incremental fund loss** at the default weight. They then changed only **Proposed RKLB weight** from 1.00% to 0.50% and pressed Enter. The closure cost stayed at $100 million and the research loss budget stayed at $75,000.

| Run | Proposed RKLB weight | Loss the reviewer saw | Loss in the saved output, rounded |
| --- | ---: | ---: | ---: |
| [Baseline](../outputs/baseline.json) | 1.00% | $98,437 | $98,437 |
| [Changed case](../outputs/changed-case.json) | 0.50% | $49,219 | $49,219 |

## Three risks that could change the recommendation

Peyton supplied the following priorities and reconsideration tests. All positions in the table are hypothetical paper positions. Live RKLB allocation is 0%.

| Risk | Evidence that would make me reconsider |
| --- | --- |
| **1. The position is too large for the downside.** The fund puts $50,000 into RKLB, and the scenario loses 98.44% of it. | I’d advance a smaller position to paper research if a saved rerun showed a loss below $7,500. At **0.07% of the fund**, the position would be $7,000 and the same scenario would lose about **$6,891**. |
| **2. Shareholders could recover a different amount in a wind-down.** The model estimates just **$0.9682 per share** after closure costs and claims. | I’d reconsider the 0.50% position if credible asset-sale values, closure-cost estimates, and a verified breakdown of who gets paid first supported recovery of at least **$52.67 per share**. At the study’s $61.96 starting price, that would bring the modeled loss within $7,500. |
| **3. The fund may have less room for losses than the app assumes.** The $75,000 budget equals a full quarterly scholarship payout, and the scenario holds every other asset flat. | I’d reconsider my $7,500 limit if the committee approved a single-company loss budget covering **$49,219** and a full-portfolio stress test showed the fund could still pay scholarships on schedule during a broader downturn. |

**Follow-up checks.** After the independent test, Codex reran the model at Peyton’s proposed 0.07% weight and $7,500 loss limit, keeping the $100 million closure cost and the same issuer downside. The modeled loss was $6,890.61, leaving $609.39 of headroom. This meets Peyton’s condition for advancing the smaller position to paper research, subject to full portfolio risk review. [Saved 0.07% run](../outputs/smaller-position.json)

For the $50,000 position, the maximum decline under Peyton’s limit is 15% ($7,500 ÷ $50,000). The required recovery is therefore $61.96 × 0.85 = $52.666 per share. At $52.66 the loss would be $7,504.84. At $52.67 it would be $7,496.77. This threshold specifies what new recovery evidence would have to support. [Saved 0.50% run](../outputs/changed-case.json)

The 0.50% run lost $49,218.68. Its paper-research recommendation uses the app’s $75,000 budget. Under Peyton’s proposed $7,500 limit, that size remains deferred. Reconsidering the limit requires both committee approval and a portfolio-wide test of quarterly scholarship payments.

## Cross-component date test

The portfolio calculation divides the issuer’s discounted exit value by the reference price to estimate the direct holding’s loss. Both per-share amounts must refer to September 10, 2026. In a temporary copy of the issuer data, the integration test changed only the stored price date to September 11. The valuation cutoff and price-source date still said September 10. As expected, `compare_position` raised a date-mismatch error before returning a portfolio recommendation. With the original inputs, the baseline reconciliation passed. Codex reran both tests with `python -m unittest discover -s tests -v` and both passed. [Date check and loss calculation](../capstone.py) · [Test cases](../tests/test_capstone.py)

## Committee evidence and reversal conditions

Peyton owns the recommendation and the interpretation of these checks. The committee owns mandate approval and the loss policy. The portfolio snapshot is September 30, 2026. Dollar losses below are direct-position stress losses with other holdings flat.

| Committee claim | Evidence, convention and test result | Evidence that would change the decision |
| --- | --- | --- |
| Advance only 0.07% to paper research under the proposed $7,500 limit. | The September 10 exit value of $0.9682 per share versus the $61.96 close implies a 98.44% decline. Applied to $7,000, the saved run loses $6,890.61. [Issuer inputs](../issuer/data/reported_financials.json) · [Run](../outputs/smaller-position.json) | Recheck the dollar exposure if the fund or weight changes. Defer if the rerun exceeds the limit. |
| Defer the 0.50% and 1.00% positions. | On the $10 million fund the positions are $50,000 and $100,000. Displayed losses were $49,219 and $98,437. A reviewer reproduced both using the README. [0.50% run](../outputs/changed-case.json) · [1.00% run](../outputs/baseline.json) | Reconsider 0.50% if verified asset-sale values, closure costs and payment priorities support at least $52.67 per share. The two excerpts reviewed provide no sale price supporting 40% inventory recovery. [Filing check](../outputs/filing-check.json) |
| Keep live direct RKLB at 0% and defer live system approval. | The $75,000 default is one quarterly payout. The $7,500 proposal is one-tenth of that payout. The model holds other assets flat, so the position test cannot establish the fund’s cash on each payment date. [Decision memo](decision-memo.md) · [Scope of the calculation](../capstone.py) | Review current inputs and mandate eligibility, then demonstrate sufficient cash at every payout under joint losses, trading costs and liquidity constraints. Revisiting the limit for the 0.50% case also requires committee approval of a budget covering $49,219. |

