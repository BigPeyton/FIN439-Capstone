# When half a percent could cost a scholarship fund $49,219

I used OpenAI Codex to connect my models, check calculations and draft this post. I used Purdue GenAI Studio to examine a claim against Rocket Lab’s filings. The analysis and recommendation are mine.

This historical paper-portfolio study is for education only and provides no investment advice.

The most interesting result in my FIN 439 capstone was a recommendation I disagreed with. My app gave a hypothetical $50,000 position in Rocket Lab the go-ahead for paper research, even though the downside case left about $781 of that position. The calculation checked out. What I wanted a scholarship committee to question was the amount it was willing to lose.

The fictional fund has $10 million and pays students $75,000 every quarter. Half a percent of its assets sounds modest. A loss of $49,219 sounds different when you think of it as nearly two-thirds of a quarterly scholarship payout. Students count on those payments arriving on schedule. I proposed a $7,500 loss limit for one company, one-tenth of a quarterly payout. The committee would have to decide whether to adopt it.

## How a stock price becomes a scholarship-fund decision

I built a Python app that connects two earlier projects. One estimates what shareholders might receive if Rocket Lab winds down in an orderly exit in 2029. The other models a scholarship portfolio holding 75% in a short-term Treasury fund and 25% in a global equity fund. Each proposed Rocket Lab position comes out of that equity allocation. A reader can change the position size, closure cost or loss budget and see the effect on the fund.

In the exit scenario, the model allows $100 million for closure costs, accounts for claims ahead of shareholders and assumes conversion of the modeled convertible claims. The result is a discounted value of $0.9682 per share against Rocket Lab’s September 10, 2026 closing price of $61.96. That implies a 98.44% decline in the direct holding. I applied it to the September 30 portfolio as a historical stress test. The exercise asks what this particular outcome would cost. Its probability remains unknown. [Model inputs and assumptions](https://github.com/BigPeyton/FIN439-Capstone/blob/main/README.md#trace-the-calculation)

## The input that changed the answer

The app starts with a 1.00% position. That puts $100,000 at risk and produces a modeled loss of $98,437, more than a full quarter’s scholarships. Before changing anything, I recorded a prediction on GitHub. Halving the position should halve the loss because the fund would own half as many shares facing the same decline. I also expected the app to change its recommendation, since its starting loss budget was $75,000.

At 0.50%, the screen showed $49,219 and advanced the position to paper research. A partner later reproduced both results using the README. I would still defer that size under my $7,500 limit. At 0.07%, the fund would put $7,000 into Rocket Lab and lose $6,890.61 in the same scenario. That leaves $609.39 under my limit. I would advance that smaller position for paper research and keep the live direct allocation at zero. [Saved smaller-position run](https://github.com/BigPeyton/FIN439-Capstone/blob/main/outputs/smaller-position.json)

## What would change my mind

One assumption worth pressing is what a buyer would pay for inventory. The model assumes a 40% recovery. Purdue GenAI Studio identified the accounting policy Rocket Lab uses to value inventory on its books. The app checked the quotation against the filing excerpt. The passage establishes how accountants measure inventory. A committee trying to estimate cash proceeds would still need a credible bid, an independent appraisal or a comparable sale covering the same inventory. [Filing check and follow-up](https://github.com/BigPeyton/FIN439-Capstone/blob/main/docs/validation-and-ai-use.md#purdue-filing-check-and-challenge)

There is a specific hurdle for reconsidering the $50,000 case. To stay within a $7,500 loss, shareholders would need to retain 85% of the $61.96 starting price, or at least $52.67 per share rounded up to the nearest cent. I would revisit that position if asset-sale evidence, credible closure costs and a verified order of creditor payments supported that recovery. I would revisit my limit if the committee approved a budget covering $49,219 and a broader downturn test showed the fund could still pay students on time.

My recommendation to the committee is to authorize research on the $7,000 case and defer using the system for live investment decisions. The current test holds every other asset flat. Before putting money to work, I would want an updated portfolio, a mandate check and a cash-flow test that includes simultaneous losses, liquidity and trading costs at each scholarship payment date. To try the app, run the default case, then change only the Rocket Lab weight to 0.50%. When the recommendation changes, look at the loss budget alongside it. That is where the committee’s judgment enters the calculation. [Run the app](https://github.com/BigPeyton/FIN439-Capstone#run-the-historical-baseline) · [Read the decision memo](https://github.com/BigPeyton/FIN439-Capstone/blob/main/docs/decision-memo.md)
