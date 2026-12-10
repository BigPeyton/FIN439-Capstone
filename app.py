import json

import streamlit as st

import capstone
import filing_check

st.set_page_config(page_title="Scholarship fund | Rocket Lab", layout="wide")
st.title("Should the scholarship fund add Rocket Lab on paper?")
st.caption("Historical decision study · USD · Direct position funded from ACWI")
st.write("Compare the existing $10 million paper portfolio with a proposed RKLB position. "
         "The study applies a conditional orderly-exit valuation and holds every other asset flat.")

st.sidebar.header("Paper scenario")
weight = st.sidebar.number_input("Proposed RKLB weight (% of fund)", min_value=0.0, max_value=25.0,
                                 value=capstone.BASE_WEIGHT_PCT, step=0.1)
closure_cost = st.sidebar.number_input("Rocket Lab closure cost (USD millions)", min_value=0.0,
                                       value=float(capstone.downside_exit.assumptions()["closure_cost"]), step=10.0)
budget = st.sidebar.number_input("Research loss budget (USD)", min_value=0, max_value=capstone.FUND_DOLLARS,
                                 value=capstone.QUARTERLY_PAYOUT, step=5000)
st.sidebar.caption("The default research budget equals one quarterly scholarship payout. "
                   "The committee has yet to approve a loss policy.")

try:
    result = capstone.compare_position(closure_cost=closure_cost, weight_pct=weight, loss_budget=budget)
except (ValueError, KeyError, OSError) as error:
    st.error(f"Scenario unavailable. {error}")
    st.stop()

st.subheader(result["paper_action"])
st.write(f'**System decision for this build** · {result["system_action"]} Live allocation is 0%.')
col1, col2, col3 = st.columns(3)
col1.metric("Conditional RKLB value at cutoff", f'${result["exit_value_usd_per_share"]:,.4f}/share')
col2.metric("Incremental fund loss", f'${result["incremental_loss_usd"]:,.0f}')
col3.metric("Share of fund lost", f'{result["incremental_loss_usd"]/result["fund_usd"]:.2%}')
st.write(f'The USD {result["direct_position_usd"]:,.0f} position is marked from the '
         f'USD {result["reference_price_usd"]:,.2f} reference close to the scenario value, '
         f'a {result["scenario_change"]:.2%} move. The estimated loss equals '
         f'{result["incremental_loss_usd"]/result["quarterly_payout_usd"]:.2f} quarterly scholarship payouts.')

st.subheader("Paper allocation")
st.table([{"Asset": name, "Original": f'{result["baseline_weights"].get(name, 0):.1%}',
           "Proposed": f'{after:.1%}'} for name, after in result["paper_weights"].items()])
st.caption(f'The original portfolio estimated {result["baseline_annual_net_return"]:.2%} annual net return '
           f'and {result["baseline_annual_volatility"]:.2%} annualized volatility. '
           'The proposed mix still needs its own return, covariance, cost and mandate analysis.')

with st.expander("Dates, evidence and decision limits", expanded=True):
    st.write(f'**Issuer** · The {result["valuation_date"]} valuation uses the same day’s unadjusted RKLB close. '
             f'The value at the cutoff assumes an orderly exit in {result["exit_year"]} and conversion of '
             'the modeled convertible claims. Asset recoveries are estimates.')
    st.write(f'**Fund** · The portfolio snapshot ends {result["fund_boundary"]}. The fund price series was '
             'retrieved October 22. This retrospective stress applies the earlier issuer shock to the later '
             'allocation. It measures an isolated direct holding and excludes embedded ETF exposure and trading costs.')
    st.write('**Reconsider** when verified recovery evidence changes the loss estimate, or the committee '
             'changes the permitted budget. Live use also requires current inputs, policy approval, '
             'liquidity evidence and full-portfolio testing.')
st.download_button("Save this run as JSON", json.dumps(result, indent=2, allow_nan=False),
                   file_name="rklb-paper-scenario.json", mime="application/json")
filing_check.show_check(capstone.downside_exit.assumptions()["recoveries"]["inventory"], result["exit_year"])
st.caption("OpenAI Codex assisted with integrating the prior models and drafting the interface. "
           "Working draft for Peyton’s review and decision. For education only.")
