# Validation and AI use

## December 9, 2026 — Baseline review and loss-limit decision

Peyton checked the default app display against the historical baseline. The proposed $100,000 paper position showed a $98,437 scenario loss, the research loss budget showed $75,000, and the displayed action was to defer the position. The $75,000 default equals one quarterly scholarship payout. [Saved run](../outputs/baseline.json)

Peyton explained the decision in the baseline review.

> I’d accept a loss of up to $7,500 on the Rocket Lab paper position because students count on the fund’s $75,000 quarterly payout, and I’d risk at most a tenth of that amount on one company. The proposed position’s modeled loss of $98,437 exceeds an entire quarter’s scholarships, so I’d pass at its current size.

The saved run uses the original $75,000 budget. The $7,500 figure records Peyton’s proposed single-company loss limit. The separate AI-closed changed-input test is pending.

OpenAI Codex helped integrate the prior models, check the baseline, and record this discussion. Peyton reviewed the displayed results and supplied the quoted decision.

## Changed-input prediction

Recorded December 9, 2026 at 9:56 p.m. EST (UTC−05:00). Peyton confirmed the changed case had not yet been run.

Input I’d change: Lower the proposed RKLB weight from 1.00% to 0.50% of the fund. I’d keep the closure cost at $100 million and the research loss budget at $75,000.

Expected loss: I’d expect the modeled loss to fall from $98,437 to about $49,219. Halving the position means the fund holds half as many shares, each facing the same modeled decline.

Expected recommendation: I’d expect the app to stop recommending deferral of the paper position because the loss would fall below its $75,000 budget. I’d still defer under my own $7,500 limit.

Peyton supplied the prediction above. At Peyton’s request, OpenAI Codex transcribed it verbatim, added the recording time, and committed it to GitHub.

## Changed-input result

Halving the RKLB weight from 1.00% to 0.50% cut the modeled loss from $98,437 to $49,219, matching my prediction to the nearest dollar. The closure cost stayed at $100 million. With the loss now below the $75,000 research budget, the app changed its recommendation from defer to advance the position to paper research, subject to a full portfolio risk review.

I’d still defer under my proposed $7,500 single-position loss limit. Saved and verified changed-case.json.

