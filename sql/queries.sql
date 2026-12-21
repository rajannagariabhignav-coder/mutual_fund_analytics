
-- 1. Top 10 mutual funds by 1-year returns
SELECT
    f.scheme_name,
    f.fund_house,
    p.return_1yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_1yr_pct DESC
LIMIT 10;


-- 2. Latest AUM by fund house
SELECT
    a.fund_house,
    a.aum_crore,
    a.num_schemes,
    d.full_date
FROM fact_aum a
JOIN dim_date d ON a.date_key = d.date_key
WHERE a.date_key = (SELECT MAX(date_key) FROM fact_aum)
ORDER BY a.aum_crore DESC;


-- 3. Average 1-year returns by fund category
SELECT
    f.category,
    ROUND(AVG(p.return_1yr_pct), 2) AS avg_return_1yr
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
GROUP BY f.category
ORDER BY avg_return_1yr DESC;


-- 4. Total investment amount by transaction type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 5. Top 10 states by transaction amount
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10;


-- 6. Monthly SIP inflow trend
SELECT
    month,
    sip_inflow_crore,
    active_sip_accounts_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- 7. Category-wise net inflows
SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow DESC;


-- 8. Sector-wise portfolio allocation
SELECT
    sector,
    ROUND(AVG(weight_pct), 2) AS avg_holding_weight_pct,
    ROUND(SUM(market_value_cr), 2) AS total_market_value
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value DESC;


-- 9. Latest benchmark index values
SELECT
    index_name,
    close_value,
    date
FROM benchmark_indices
WHERE date = (SELECT MAX(date) FROM benchmark_indices)
ORDER BY close_value DESC;


-- 10. Latest NAV of each mutual fund
SELECT
    f.scheme_name,
    f.fund_house,
    n.nav,
    d.full_date
FROM fact_nav n
JOIN dim_fund f ON n.amfi_code = f.amfi_code
JOIN dim_date d ON n.date_key = d.date_key
WHERE n.date_key = (
    SELECT MAX(n2.date_key)
    FROM fact_nav n2
    WHERE n2.amfi_code = n.amfi_code
)
ORDER BY n.nav DESC;
