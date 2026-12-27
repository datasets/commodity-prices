<a className="gh-badge" href="https://datahub.io/core/commodity-prices"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

A pound of cotton cost 90 cents in November 2026, almost exactly what it cost in January 1980. Copper cost five times what it did then. Monthly prices and price indices for more than 50 commodities, from oil and wheat to copper and coffee, since 1980, from the [International Monetary Fund (IMF)](https://www.imf.org).

## Data

- `data/commodity-prices_v2.csv`: the current file. Monthly, January 1980 to the IMF's latest month (the last two years from the IMF's data API, which is updated before its workbook): 9 price indices (2016 = 100), the crude oil price index, and prices for 52 commodities in US dollars or cents. Each column's description in `datapackage.json` gives the IMF series code, the exact market and the unit.
  Most prices start in 1980, but in the IMF's current file bananas, beef, lamb, rice and salmon start only in May 2010, chicken in 2003, natural gas in 1985 (Europe), 1991 (US) and 1992 (Japan), and the crude oil price index in 1991. The crude oil prices themselves start in 1980. For bananas, beef, lamb, rice, salmon and chicken before then, use the earlier file below.
- `data/commodity-prices.csv`: the IMF's earlier file, February 1980 to June 2017, with indices based on 2005 = 100. No longer updated.

Fixed 19 Dec 2026: the IMF workbook had gained columns, and the copy had been written by position, so every column after the first held the wrong series (for example, "Non-Fuel Price Index" held the all-commodities-except-gold index). Columns are now picked by IMF series code. Two columns changed: the European natural gas price is now the Netherlands TTF price (IMF replaced the Russian border price in Germany under the same code), and the European sugar import price is gone (no longer in the IMF file).

## Source and licence

Source: International Monetary Fund, [Primary Commodity Prices](https://www.imf.org/en/Research/commodity-prices).

The IMF's [special terms for statistical data](https://www.imf.org/en/About/copyright-and-terms) let you download, copy, adapt, publish and share the figures if you credit the IMF and say what you changed. For commercial reuse, ask the IMF first (copyright@imf.org).
