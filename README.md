<a className="gh-badge" href="https://datahub.io/core/commodity-prices"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

World commodity prices in November 2026 were about twice their 2016 level, up a quarter in a year and not far below their 2022 peak. Monthly prices and price indices for more than 50 commodities, from oil and wheat to copper and coffee, since 1980, from the [International Monetary Fund (IMF)](https://www.imf.org).

**All rights are reserved**

## Data

- `data/commodity-prices_v2.csv`: the current file. Monthly, January 1980 to the IMF's latest month (the last two years from the IMF's data API, which is updated before its workbook): 9 price indices (2016 = 100), the crude oil price index, and prices for 52 commodities in US dollars or cents. Each column's description in `datapackage.json` gives the IMF series code, the exact market and the unit.
- `data/commodity-prices.csv`: the IMF's earlier file, February 1980 to June 2017, with indices based on 2005 = 100. No longer updated.

Fixed 19 Dec 2026: the IMF workbook had gained columns, and the copy had been written by position, so every column after the first held the wrong series (for example, "Non-Fuel Price Index" held the all-commodities-except-gold index). Columns are now picked by IMF series code. Two columns changed: the European natural gas price is now the Netherlands TTF price (IMF replaced the Russian border price in Germany under the same code), and the European sugar import price is gone (no longer in the IMF file).

### License

The IMF grants permission to visit its Sites and to download and copy information,
documents, and materials from the Sites for personal, noncommercial usage only,
without any right to resell or redistribute or to compile or create derivative works,
subject to these Terms and Conditions of Usage and also subject to more specific
restrictions that may apply to particular information within the Sites.
Any rights not expressly granted herein are reserved.

For more information please visit: [Copyright and Usage](http://www.imf.org/external/terms.htm).