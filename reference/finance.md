# Finance reference

Definitions differ between companies and countries. Always write down the client's own
definition first; use these as defaults and say when you do.

## P&L cascade

| Line | Formula | Watch for |
|---|---|---|
| Gross revenue (GMV for marketplaces) | Units x list price | Not revenue for marketplaces; only the take rate is |
| Net revenue | Gross revenue - discounts - returns - GST / VAT | Use net revenue as the base for every % |
| COGS | Materials + direct labour + inbound freight + manufacturing overhead (or purchase cost for traders) | Whether packaging, inbound logistics and write-offs sit here |
| Gross profit / gross margin | Net revenue - COGS | Inventory valuation changes move it |
| **CM1** | Net revenue - COGS (product contribution) | Some companies put packaging in CM1, others in CM2 |
| **CM2** | CM1 - variable fulfilment: outbound logistics, last mile, packaging, payment gateway fees, marketplace commission, returns and reverse logistics | Cost-to-serve; the metric that varies most by channel |
| **CM3** | CM2 - marketing (performance + brand), or only variable marketing | Say whether brand spend is included |
| Opex / fixed costs | People, rent, tech, G&A not tied to volume | Semi-variable costs: say how they were split |
| **EBITDA** | Earnings before interest, tax, depreciation and amortisation = CM3 - fixed costs | Ind AS 116 / IFRS 16 moves rent below EBITDA, flattering it; quote pre- and post-lease figures where it matters |
| Adjusted EBITDA | EBITDA excluding one-offs (ESOP cost, restructuring, litigation) | List every adjustment; sceptics read it as "EBITDA before bad things" |
| EBIT | EBITDA - depreciation and amortisation | Capitalised software or development cost inflates EBITDA |
| PBT / PAT | EBIT - interest (+ other income) / - tax | Other income (treasury) can hide operating losses |

## Unit economics

| Metric | Formula |
|---|---|
| AOV (average order value) | Net revenue / orders |
| Contribution per order | CM2 (or CM3) / orders |
| CAC (customer acquisition cost) | Acquisition marketing spend / new customers acquired (blended vs paid: say which) |
| Retention / repeat rate | Customers active in period n / cohort size, by cohort |
| LTV (lifetime value) | Sum over the customer's life of contribution (not revenue) per period x retention, discounted; simple form = contribution per order x orders per year x expected years |
| LTV / CAC | > 3 is the common rule of thumb for healthy consumer businesses; check payback too |
| CAC payback | CAC / monthly contribution per customer (months) |
| Cost to serve | All variable costs from order to delivery and return, per order or per customer |
| Break-even volume | Fixed costs / contribution per unit |
| Operating leverage | % change in EBITDA / % change in revenue |

## Bridges and decompositions

- **Price-volume-mix (PVM)** for products i, with total volume Q = sum of Q_i and old
  shares s0_i = Q0_i / Q0:
  - Volume effect = (Q1 - Q0) x sum(s0_i x P0_i) (more units at the old mix and prices)
  - Mix effect = sum((Q1_i - s0_i x Q1) x P0_i) (shift between products at old prices)
  - Price effect = sum((P1_i - P0_i) x Q1_i)
  The three add exactly to sum(Q1_i x P1_i) - sum(Q0_i x P0_i). Use unit margin instead of
  price to decompose a margin change.
- **EBITDA bridge:** start EBITDA + price + volume + mix + input cost inflation +
  productivity + one-offs + other = end EBITDA. Must tie exactly.
- **Profit tree:** Profit = Revenue - Cost; Revenue = Customers x Orders per customer x AOV;
  Cost = Variable cost per order x Orders + Fixed cost. Extend each branch to levers
  management controls.
- **DuPont:** ROE = Net margin x Asset turnover x Equity multiplier.

## Cash and capital

| Metric | Formula |
|---|---|
| Working capital | Receivables + inventory - payables |
| DSO / DIO / DPO | Receivables / revenue x 365; Inventory / COGS x 365; Payables / COGS x 365 |
| Cash conversion cycle | DSO + DIO - DPO |
| Free cash flow (FCF) | EBITDA - tax - capex - change in working capital (or CFO - capex) |
| Cash runway | Cash / monthly cash burn |
| ROIC | NOPAT / (net working capital + net fixed assets), compare with WACC |
| NPV | Sum of cash flows / (1 + r)^t - investment, at a stated discount rate |
| IRR | Discount rate at which NPV = 0 |
| Payback | Years until cumulative cash flow turns positive |

## Valuation shortcuts (for context, not as the answer)
EV = equity value + net debt. EV / EBITDA, EV / revenue and P/E multiples from listed peers;
DCF for anything strategic. Always state the multiple's source and date.

## Common traps
1. Percentages on different bases (gross vs net revenue).
2. Double counting the same saving in two initiatives.
3. Run-rate vs in-year impact mixed up.
4. Averages that hide the distribution: always look at the 80/20 by customer, SKU, channel.
5. Allocated fixed costs making a profitable product look unprofitable: decide on contribution first.
6. Marketplace revenue reported gross.
7. One-offs that recur every year.
