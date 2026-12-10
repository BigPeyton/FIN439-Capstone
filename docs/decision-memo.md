# Scholarship Fund Investment Committee | Rocket Lab decision memo

I used OpenAI Codex to integrate the models, check the calculations and draft this memo, and Purdue GenAI Studio to review filing evidence. I take responsibility for the analysis and the recommendation.

This historical paper-portfolio study is for education only and provides no investment advice.

## Committee decision

**Advance a $7,000 Rocket Lab (RKLB) position to paper research, defer the $50,000 and $100,000 proposals, and keep the live direct RKLB allocation at 0%.** The $10 million fund pays $75,000 in scholarships each quarter. I would risk at most one-tenth of one payout, or $7,500, on a single company. This is my proposed limit and requires committee approval.

**Defer approval of the system for live investment decisions.** It can reproduce the loss on a direct holding under a specified downside. Before authorizing live use, the committee needs current inputs, confirmation that the mandate permits the position, and a portfolio-wide stress test showing that scholarships can still be paid on schedule. [Validation record](validation-and-ai-use.md)

## What the three runs show

The paper portfolio starts at 75% SGOV and 25% ACWI. Each proposal funds RKLB by reducing ACWI. The issuer model estimates a discounted value of $0.9682 per share in a 2029 orderly exit, assuming $100 million of closure costs and conversion of the modeled convertible claims. Against the September 10, 2026 unadjusted close of $61.96, that implies a 98.44% loss on the direct holding. Applying that decline to the September 30 portfolio is a retrospective stress test. [Issuer inputs](../issuer/data/reported_financials.json) · [Exit assumptions](../issuer/data/downside_exit_assumptions.json)

| Direct RKLB weight | Paper position | Modeled loss | Budget entered in app | My decision under $7,500 limit |
| ---: | ---: | ---: | ---: | --- |
| 1.00% | $100,000 | $98,437 | $75,000 | Defer |
| 0.50% | $50,000 | $49,219 | $75,000 | Defer |
| 0.07% | $7,000 | $6,891 | $7,500 | Advance to paper research |

At 0.50%, the app advanced the proposal because $49,219 falls below its $75,000 budget. That loss exceeds my limit. At 0.07%, the modeled loss is $6,890.61, leaving $609.39 under my limit. Even a total loss of the fully funded $7,000 holding would fit the direct-position budget. Other holdings could still fall at the same time. [1.00% run](../outputs/baseline.json) · [0.50% run](../outputs/changed-case.json) · [0.07% run](../outputs/smaller-position.json)

## What would change my recommendation

- **Position size.** Keep paper research at $7,000 under the current assumptions. Recheck the dollar exposure if the fund size or proposed weight changes. A modeled loss above $7,500 would reverse my decision to advance it.
- **Shareholder recovery.** I would reconsider the $50,000 case if credible bids or appraisals, closure-cost estimates and a verified order of creditor payments supported at least **$52.67 per share**. At that recovery, the loss would be $7,496.77. The filing check found that Rocket Lab’s inventory accounting policy supplies no sale price to substantiate the model’s 40% inventory recovery assumption. [Filing evidence and challenge](validation-and-ai-use.md#purdue-filing-check-and-challenge)
- **Scholarship capacity.** I would reconsider the loss limit only if the committee approved a single-company budget covering **$49,219** and a broader downturn test demonstrated sufficient cash for each quarterly payout. The current scenario holds other assets flat. That test must account for RKLB exposure already inside funds, correlated losses, liquidity and trading costs.

A partner reproduced the first two losses using the README, and the integration test blocked a recommendation when the valuation and price dates conflicted. Those checks support using the tool for paper research. The outstanding decision is whether the whole fund could absorb a loss and still pay students on time. [Partner run](validation-and-ai-use.md#partner-run-using-the-readme) · [Integration tests](../tests/test_capstone.py)
