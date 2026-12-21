

\# Mutual Fund Analytics – Data Dictionary



\## Project Overview

This data dictionary describes the tables and columns used in the Mutual Fund Analytics project.



Database: SQLite  

Database file: bluestock\_mf.db  

Total source datasets: 10



\## 1. dim\_fund

Stores mutual fund scheme information.



| Column | Description |

|---|---|

| amfi\_code | Unique AMFI scheme code (Primary Key) |

| fund\_house | Mutual fund company |

| scheme\_name | Name of the mutual fund |

| category | Fund category |

| sub\_category | Fund subcategory |

| plan | Direct or Regular plan |

| launch\_date | Scheme launch date |

| benchmark | Benchmark index |

| expense\_ratio\_pct | Expense ratio percentage |

| exit\_load\_pct | Exit load percentage |

| min\_sip\_amount | Minimum SIP amount |

| min\_lumpsum\_amount | Minimum lump sum investment |

| fund\_manager | Fund manager name |

| risk\_category | Risk classification |

| sebi\_category\_code | SEBI category code |



\## 2. dim\_date

Stores calendar information for analysis.



| Column | Description |

|---|---|

| date\_key | Date in YYYYMMDD format (Primary Key) |

| full\_date | Complete calendar date |

| year | Calendar year |

| month | Month number |

| quarter | Calendar quarter |



\## 3. fact\_nav

Stores historical Net Asset Value information.



| Column | Description |

|---|---|

| amfi\_code | Mutual fund scheme code (Foreign Key) |

| date\_key | NAV date (Foreign Key) |

| nav | Net Asset Value |



\## 4. fact\_transactions

Stores investor transaction details.



| Column | Description |

|---|---|

| transaction\_id | Unique transaction ID (Primary Key) |

| investor\_id | Investor identifier |

| date\_key | Transaction date (Foreign Key) |

| amfi\_code | Mutual fund scheme code (Foreign Key) |

| transaction\_type | SIP, Lumpsum or Redemption |

| amount\_inr | Transaction amount in INR |

| state | Investor state |

| city | Investor city |

| city\_tier | City classification |

| age\_group | Investor age group |

| gender | Investor gender |

| annual\_income\_lakh | Annual income in lakhs |

| payment\_mode | Payment method |

| kyc\_status | KYC verification status |



\## 5. fact\_performance

Stores mutual fund performance and risk metrics.



| Column | Description |

|---|---|

| amfi\_code | Mutual fund scheme code (Primary Key and Foreign Key) |

| return\_1yr\_pct | One-year return |

| return\_3yr\_pct | Three-year return |

| return\_5yr\_pct | Five-year return |

| benchmark\_3yr\_pct | Three-year benchmark return |

| alpha | Excess return measure |

| beta | Market sensitivity |

| sharpe\_ratio | Risk-adjusted return measure |

| sortino\_ratio | Downside risk-adjusted return |

| std\_dev\_ann\_pct | Annualized standard deviation |

| max\_drawdown\_pct | Maximum observed drawdown |

| aum\_crore | Assets under management |

| expense\_ratio\_pct | Expense ratio |

| morningstar\_rating | Morningstar rating |

| risk\_grade | Risk classification |

| expense\_ratio\_anomaly | Expense ratio anomaly flag |



\## 6. fact\_aum

Stores fund house Assets Under Management information.



| Column | Description |

|---|---|

| date\_key | Reporting date (Foreign Key) |

| fund\_house | Mutual fund company |

| aum\_crore | Assets under management in crores |

| num\_schemes | Number of schemes |



\## 7. monthly\_sip\_inflows

Stores monthly SIP investment statistics.



| Column | Description |

|---|---|

| month | Reporting month |

| sip\_inflow\_crore | Monthly SIP inflow |

| active\_sip\_accounts\_crore | Active SIP accounts |

| new\_sip\_accounts\_lakh | New SIP accounts |

| sip\_aum\_lakh\_crore | SIP assets under management |

| yoy\_growth\_pct | Year-over-year growth percentage |



\## 8. category\_inflows

Stores mutual fund category-wise net inflows.



| Column | Description |

|---|---|

| month | Reporting month |

| category | Mutual fund category |

| net\_inflow\_crore | Net inflow amount |



\## 9. industry\_folio\_count

Stores mutual fund industry folio statistics.



| Column | Description |

|---|---|

| month | Reporting month |

| total\_folios\_crore | Total folio count |

| equity\_folios\_crore | Equity folio count |

| debt\_folios\_crore | Debt folio count |

| hybrid\_folios\_crore | Hybrid folio count |

| others\_folios\_crore | Other folio count |



\## 10. portfolio\_holdings

Stores mutual fund portfolio stock holdings.



| Column | Description |

|---|---|

| amfi\_code | Mutual fund scheme code |

| stock\_symbol | Stock ticker symbol |

| stock\_name | Company or stock name |

| sector | Industry sector |

| weight\_pct | Portfolio holding weight |

| market\_value\_cr | Market value in crores |

| current\_price\_inr | Current stock price |

| portfolio\_date | Portfolio reporting date |



\## 11. benchmark\_indices

Stores historical benchmark index values.



| Column | Description |

|---|---|

| date | Benchmark observation date |

| index\_name | Benchmark index name |

| close\_value | Closing index value |



\## Data Quality Summary



\- 10 original datasets cleaned.

\- 87,533 cleaned records retained.

\- Duplicate records checked and handled.

\- Missing values reviewed.

\- Invalid dates and numeric values checked.

\- SQLite foreign key validation completed with zero errors.



\## Project Deliverables



1\. Ten cleaned CSV datasets.

2\. SQLite database: bluestock\_mf.db

3\. Database schema: schema.sql

4\. Analytical queries: sql/queries.sql

5\. Data dictionary: data\_dictionary.md



