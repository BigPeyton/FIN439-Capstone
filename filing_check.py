"""Check filing evidence for the inventory recovery used by the orderly-exit model."""
import json
import os
import re
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import streamlit as st


SOURCES = {
    "K25": (
        "2025 Form 10-K, Inventories accounting policy, F-11",
        "https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm",
        "Inventories are recorded at actual acquisition costs and adjusted to the lower of cost or estimated net realizable value.",
    ),
    "Q26": (
        "June 2026 Form 10-Q, Note 7, USD thousands, June 2026 and December 2025 columns",
        "https://www.sec.gov/Archives/edgar/data/1819994/000181999426000062/rklb-20260630.htm",
        "Total inventories | $ 266,931 | $ 158,407",
    ),
}
URL = "https://genai.rcac.purdue.edu/api/chat/completions"
DEFAULT_MODEL = "gpt-oss:120b"


def make_prompt(rate, exit_year):
    evidence = "\n".join(f"{key} | {title}\n{quote}" for key, (title, _, quote) in SOURCES.items())
    return (
        f"Review this claim for a scholarship fund: Rocket Lab's filings substantiate receiving "
        f"{rate:.1%} of inventory carrying value in an orderly exit in {exit_year}. "
        "Use only the excerpts below. Distinguish the accounting measurement from cash sale proceeds. "
        "Select the most relevant passage. Explain what it establishes and give a specific due-diligence "
        "question that could change the committee's reliance on the assumption. "
        'Return one JSON object with string fields "verdict" (supported or unestablished), '
        '"source" (K25 or Q26), "quote" (one complete excerpt exactly as supplied), '
        '"reason" (one sentence) and "question" (one question).\n\n' + evidence
    )


def request_review(prompt, model, key):
    """Make the Purdue Studio API call. The request contains the public filing task only."""
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], "stream": False}
    request = Request(URL, data=json.dumps(body).encode(), headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json",
    })
    try:
        with urlopen(request, timeout=90) as response:
            reply = json.load(response)["choices"][0]["message"]["content"]
        if not isinstance(reply, str) or not reply.strip():
            raise ValueError("Empty response.")
    except HTTPError as exc:
        raise ValueError(f"Purdue returned HTTP {exc.code}. Check account access and the model ID, or use the manual route.") from exc
    except (URLError, TimeoutError, OSError, KeyError, IndexError, TypeError, ValueError) as exc:
        raise ValueError("Purdue did not return a readable response. Retry or use the manual route.") from exc
    return reply


def validate_reply(raw):
    """Require a cited passage and prevent accounting evidence from certifying an exit rate."""
    text = raw.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*\n(.*?)\n```$", r"\1", text, flags=re.I | re.S)
    try:
        answer = json.loads(text)
    except ValueError as exc:
        raise ValueError("The reply must contain one JSON object.") from exc
    fields = {"source", "quote", "verdict", "reason", "question"}
    if (not isinstance(answer, dict) or set(answer) != fields
            or any(not isinstance(value, str) or not value.strip() for value in answer.values())):
        raise ValueError("The reply needs a verdict, a source, its exact quote, a reason and a diligence question.")
    source = SOURCES.get(answer["source"])
    if source is None or answer["quote"].strip() != source[2]:
        raise ValueError("The quote does not match the cited excerpt. Check the passage in the filing.")
    # Both curated passages concern book inventory. Neither supplies an exit bid or recovery rate.
    if answer["verdict"] != "unestablished":
        raise ValueError("These excerpts provide no exit recovery rate. Treat the rate as an analyst assumption.")
    return answer


def show_check(rate, exit_year):
    st.subheader("Filing check for the committee")
    st.write(f"The exit valuation assumes cash proceeds of {rate:.0%} of inventory carrying value "
             f"in {exit_year}. Test the filing support before relying on that assumption.")
    for title, url, quote in SOURCES.values():
        st.markdown(f"[{title}]({url})")
        st.text(quote)
    prompt = make_prompt(rate, exit_year)
    with st.expander("Exact prompt for Purdue GenAI Studio"):
        st.code(prompt, language=None)
    model = st.text_input("Purdue model ID", value=os.environ.get("GENAI_MODEL") or DEFAULT_MODEL)
    api_key = os.environ.get("GENAI_API_KEY")
    if not api_key:
        st.caption("For the API route, set GENAI_API_KEY before launching the app. "
                   "The manual route below also works with a Purdue Studio chat.")
    raw, route = None, None
    if st.button("Check filings with Purdue", disabled=not api_key or not model.strip()):
        st.session_state.pop("filing_record", None)
        try:
            with st.spinner("Reviewing filing evidence"):
                raw = request_review(prompt, model.strip(), api_key)
            route = "Purdue API"
        except ValueError as exc:
            st.error(str(exc))
    with st.expander("Manual Purdue Studio run"):
        st.markdown("Send the exact prompt to [Purdue GenAI Studio](https://genai.rcac.purdue.edu/). "
                    "Enter the model ID above and paste the full reply below.")
        pasted = st.text_area("Purdue Studio reply")
        if st.button("Check pasted reply", disabled=not pasted.strip() or not model.strip()):
            raw, route = pasted, "Purdue chat (manually supplied)"
    if raw is not None:
        record = {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "route": route,
                  "model": model.strip(), "prompt": prompt, "raw_reply": raw,
                  "sources": {key: item[1] for key, item in SOURCES.items()}}
        try:
            record["checked_reply"] = validate_reply(raw)
        except ValueError as exc:
            record["guard_error"] = str(exc)
        st.session_state["filing_record"] = record
    record = st.session_state.get("filing_record")
    if not record or record["prompt"] != prompt or record["model"] != model.strip():
        st.info("Committee evidence status: inventory recovery awaits review.")
        return
    if "guard_error" in record:
        st.warning("Filing response rejected. " + record["guard_error"])
    else:
        answer = record["checked_reply"]
        st.warning("Committee evidence status: recovery is unsubstantiated by these excerpts. "
                   "Obtain sale evidence before relying on this input for approval.")
        st.write(f"Model interpretation for analyst review ({answer['source']})")
        st.text(answer["reason"])
        st.write("Model's diligence question for the committee")
        st.text(answer["question"])
    st.download_button("Save filing-check evidence", json.dumps(record, indent=2, ensure_ascii=False),
                       file_name="filing-check.json", mime="application/json")
