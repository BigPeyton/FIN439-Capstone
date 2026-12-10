"""Historical study of a direct Rocket Lab position in the scholarship paper fund."""
import json
import math
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# The original projects import their sibling modules by name.
sys.path[:0] = [str(ROOT / "issuer" / "src"), str(ROOT / "fund")]
import downside_exit
import model as fund_model

FUND_DOLLARS = 10_000_000
QUARTERLY_PAYOUT = 75_000
BASE_WEIGHT_PCT = 1.0


def check_dates(valuation_day, quote_day, quoted_source_day, fund_day):
    if quote_day != valuation_day or quote_day != quoted_source_day:
        raise ValueError("RKLB price and valuation dates must match the price source.")
    if valuation_day > fund_day:
        raise ValueError("The issuer scenario postdates the fund snapshot.")


def compare_position(*, closure_cost, weight_pct, loss_budget):
    """Run the original engines and isolate the incremental RKLB mark-to-scenario loss."""
    if not all(math.isfinite(x) and x >= 0 for x in (closure_cost, weight_pct, loss_budget)):
        raise ValueError("Enter finite, nonnegative assumptions.")
    if weight_pct > 100 or loss_budget > FUND_DOLLARS:
        raise ValueError("The position and loss budget must fit within the fund.")

    reported = json.loads((ROOT / "issuer/data/reported_financials.json").read_text(encoding="utf-8"))
    quote = reported["market_price"]
    valuation_day = datetime.fromisoformat(reported["valuation_cutoff"]).date()
    quote_day = date.fromisoformat(quote["date"])
    quote_source = reported["sources"][quote["source_id"]]
    fund = fund_model.solve()
    fund_day = date.fromisoformat(fund["inputs"]["end"])
    check_dates(valuation_day, quote_day, date.fromisoformat(quote_source["measurement_date"]), fund_day)

    assumptions = downside_exit.assumptions()
    assumptions["closure_cost"] = closure_cost
    issuer = downside_exit.evaluate(assumptions)
    scenario_price = issuer["equity_if_converted"]["price"]
    reference_price = quote["close_usd_per_share"]
    if not math.isfinite(reference_price) or reference_price <= 0:
        raise ValueError("The dated RKLB closing price must be positive and finite.")
    if not math.isfinite(scenario_price) or scenario_price < 0:
        raise ValueError("The per-share scenario requires review before it can be used.")

    selected = fund["selected"]
    if selected is None:
        raise ValueError("The fund engine could not select a feasible baseline allocation.")
    weights = selected["weights"].copy()
    weight = weight_pct / 100
    if weight > weights["ACWI"]:
        raise ValueError("This paper position exceeds the ACWI allocation available to fund it.")
    weights["ACWI"] -= weight
    weights["RKLB"] = weight
    position = FUND_DOLLARS * weight
    relative_change = scenario_price / reference_price - 1
    loss = max(0.0, -position * relative_change)
    if position == 0:
        action = "Retain the original paper portfolio."
    elif weight > 0.08:
        action = "Defer the proposed paper position. Direct RKLB weight exceeds the 8% company limit."
    elif loss > loss_budget:
        action = "Defer the proposed paper position. Its scenario loss exceeds the research budget."
    else:
        action = "Advance the position to paper research, subject to a full portfolio risk review."
    return {
        "valuation_date": valuation_day.isoformat(), "reference_price_date": quote_day.isoformat(),
        "fund_boundary": fund_day.isoformat(), "reference_price_usd": reference_price,
        "exit_year": issuer["exit_year"], "closure_cost_usd_millions": closure_cost,
        "exit_value_usd_per_share": scenario_price, "scenario_change": relative_change,
        "fund_usd": FUND_DOLLARS, "quarterly_payout_usd": QUARTERLY_PAYOUT,
        "baseline_weights": selected["weights"], "baseline_annual_net_return": selected["net_return"],
        "baseline_annual_volatility": selected["volatility"], "paper_weights": weights,
        "direct_position_usd": position, "incremental_loss_usd": loss,
        "research_budget_usd": loss_budget, "live_weight": 0.0, "paper_action": action,
        "system_action": "Defer system approval pending independent validation and review of the full mandate.",
    }


if __name__ == "__main__":
    print(json.dumps(compare_position(closure_cost=downside_exit.assumptions()["closure_cost"],
                                      weight_pct=BASE_WEIGHT_PCT, loss_budget=QUARTERLY_PAYOUT),
                     indent=2, allow_nan=False))
