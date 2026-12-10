# Should the scholarship fund research a direct Rocket Lab position?

OpenAI Codex assisted with model integration, interface code, and the checks in this working draft. Peyton is responsible for the analysis, validation, and final recommendation. This project is for educational use only.

## Run the historical baseline

From this folder with Python 3.13, run the following commands. The app reads the included historical data and opens in your browser.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Keep the three sidebar defaults for the first run. The main screen displays the issuer value, the fund loss, the portfolio action, and the system decision. Use **Save this run as JSON** to keep the inputs and results together. You can also [inspect the saved baseline](outputs/baseline.json).

## Financial decision

The fictional scholarship fund has $10 million and pays $75,000 quarterly. Project 2 selected 75% SGOV and 25% ACWI for a paper portfolio. This study asks whether to replace one percentage point of ACWI with a $100,000 direct RKLB position. The 1% weight and a $75,000 single-scenario loss budget are provisional research assumptions selected for this first build. The committee has not approved them.

After reviewing the default output, Peyton proposed a $7,500 single-company loss limit. The app defaults reproduce the original run. [Baseline review and rationale](docs/validation-and-ai-use.md)

Project 1's September 10, 2026 valuation estimates $0.9682 per share in a conditional 2029 orderly exit, assuming conversion of the modeled convertible claims. The September 10 unadjusted reference close is $61.96. Applying their ratio to the proposed direct holding produces a loss of **$98,437**, or **1.31 quarterly payouts**. The draft rule defers the paper position. Defer system approval until independent validation and review of the full mandate. Live allocation is 0%.

The issuer value is discounted to September 10. The fund allocation uses data through September 30, retrieved October 22. Applying the earlier shock to the later allocation is a retrospective stress exercise. All other holdings stay flat. The loss measures direct exposure only. The original four-ETF model supplies the baseline, and its return and volatility estimates apply only to that portfolio. Full portfolio covariance, embedded RKLB exposure, execution costs, and mandate eligibility still require review.

## Trace the calculation

| Step | Source and calculation |
|---|---|
| Corporate scenario | [Original Project 1](https://github.com/BigPeyton/Project-1/blob/4614a8c7b557fe9437f17daf4305f3be771d1421/outputs/downside-exit.md) and [reused model](issuer/src/downside_exit.py). The original discounted cash-flow and equity bridge calculate the conditional value per share. |
| Compared price | [Archived issuer data](issuer/data/reported_financials.json) includes the quote, price basis, source, and measurement date. |
| Portfolio | [Original Project 2](https://github.com/BigPeyton/TICKER-research/tree/b5219bd76f341013af1c47ab16011be700c5d2e9/FIN439-Project2-ready-20261117/ready-to-upload/project2) and [reused engine](fund/model.py). The engine recomputes the baseline weights from the included fund data. |
| Scenario loss | [Integration](capstone.py) multiplies the direct position by the percentage decline from the dated reference close to the conditional value. The research budget and the direct company limit determine the paper action. |

## Reproduce the engineering checks

```powershell
python capstone.py
python -m unittest discover -s tests -v
```

The first command prints the baseline. The tests reconcile it to the prior projects and feed a conflicting quote date into the integration using a temporary copy. The app must stop before issuing a portfolio recommendation when those dates conflict. These checks were designed with AI assistance. The student's independent prediction, changed run, reviewer cold run, and Purdue GenAI Studio feature are pending.
