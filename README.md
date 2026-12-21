# Spreadline track record

The live, timestamped record of Spreadline's merger-arbitrage trading desk: one file per trading day with the
book it held, written after the close and published here before the next day's prices were known.

- `YYYY-MM-DD.json`: that day's positions (deal, weight, price, offer, our odds, the market's odds, verdict).
- `ledger.json`: every day in one file (what the Spreadline site reads).
- `prices.csv`: the closing prices used to score the book, so anyone can recompute the returns.
- `verify.py`: checks that no day was edited or removed (each file carries the hash of the day before).

How returns are counted: each day's book is entered at the close of the NEXT trading day, never at the prices it
was decided on. Stock deals are hedged; cash earns the 13-week T-bill; trading costs and borrow fees are not
counted. This is a paper portfolio for research, not investment advice.

The research and the full site: [spreadline.onrender.com](https://spreadline.onrender.com).
