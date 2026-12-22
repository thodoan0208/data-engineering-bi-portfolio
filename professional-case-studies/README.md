# Professional Analytics Case Studies | Tracy Doan

**Analytics engineering · Business intelligence · Product and operational analytics**

This collection connects high-level professional responsibilities to independently constructed, reproducible examples. The examples are **synthetic portfolio reconstructions**, not deliverables from any employer. All records, business rules, amounts, alerts and results in the demo are fictional. No proprietary data, source code, schemas, business policies or internal screenshots are included. The examples do not establish employer impact.

## Case study index

| Case | Professional context (high-level) | Independent demonstration | Relevant roles |
|---|---|---|---|
| [01 Banking sales and incentive analytics](#01-banking-sales-and-incentive-analytics) | Banking analytics engineering: pipelines, analytical models and sales reporting | Eligible sales, duplicate prevention, illustrative reward | Analytics Engineer, Senior BI |
| [02 Commercial BI and finance reconciliation](#02-commercial-bi-and-finance-reconciliation) | THACO Group: commercial dashboards and financial data validation | Monthly sales, gross profit, margin and control totals | Senior DA, Product DA, BI |
| [03 HR data migration quality](#03-hr-data-migration-quality) | THACO Group: quality KPIs, monitoring and UAT | Source/target key and value reconciliation | Analytics Engineer |
| [04 SQL reporting automation](#04-sql-reporting-automation) | FPT Software: BI, SQL reporting and variance analysis | Repeatable daily actual-versus-target reporting | Senior DA, BI |
| [05 Supplier and operations analytics](#05-supplier-and-operations-analytics) | Wrapex Ltd (Prowrap): operational, supplier and cost data analysis | Weighted fill rate, delivery timeliness and received cost | Operations DA, BI |

## Run locally

```bash
cd professional-case-studies
python demo.py
```

Python 3.9+ and its standard library (SQLite, JSON, unittest) only. No network, credentials or dependencies required. The program builds fresh in-memory tables, runs five SQL queries, prints JSON and runs assertions. **7 automated tests passed in the local verification on 22 December 2026.** The tested artifacts are the SQLite/Python examples; production platform integrations and native Power BI reports are not included or tested.

## 01 Banking sales and incentive analytics

**Experience context:** ETL/ELT, analytical data models, banking sales performance and incentive reporting, SQL optimisation and reconciliation with business/finance stakeholders. The independent example does not reproduce employer incentive rules.

**Business question:** How can an analyst measure eligible sales consistently while preventing duplicate event IDs?

**Design:** Synthetic event grain = one event_id. Primary key rejects duplicate events; approved eligibility flag defines eligible sales; illustrative reward rate is **fictional 2%**, not company policy. In production, reconcile to approved source totals, version business definitions, monitor late arrivals and design idempotent loads; those features are not implemented here.

**Synthetic result:** Agent A has 1,500 total sales and 1,000 eligible sales; simulated reward 20. Agent B has 800 eligible sales and simulated reward 16. Duplicate event insert is rejected. Explain the grain, reconciliation, and policy versioning when discussing this example.

## 02 Commercial BI and finance reconciliation

**Experience context:** Centralised BI dashboards and financial models to support leadership; analyse revenue and channel variance and reconcile with finance.

**Business question:** Which monthly performance metrics agree with finance controls?

**Design:** Period/channel sales and cost data; total revenue, gross profit and weighted margin (sum profit / sum revenue), independently joined finance totals. Illustrative dashboard could include month/channel slicers, revenue, margin and exception table; not a delivered PBIX.

**Synthetic result:** January matches the control total (3,000, margin 30%); February model revenue 3,000 vs control 2,990 produces a 10-unit exception, margin 35%. Investigate before publishing.

## 03 HR data migration quality

**Experience context:** HR platform migration, quality KPI definition, monitoring dashboards and UAT coordination.

**Business question:** Are matching record counts sufficient to approve a migration?

**Design:** One synthetic record per ID, no person identifiers; compare source and target keys in both directions, then compare values for matched IDs. A real UAT process should agree on critical fields and release criteria.

**Synthetic result:** Source and target both have four records, but three matched keys, one missing key, one unexpected key and one mismatched department. Equal counts alone cannot pass UAT.

## 04 SQL reporting automation

**Experience context:** Translate business requirements into reports and Power BI dashboards; automated SQL reporting and exploratory/variance analysis.

**Business question:** How can recurring daily performance reports avoid inconsistent calculations?

**Design:** One row per day; reusable query calculates signed actual-minus-target variance and percentage with safe zero-denominator handling. Real delivery would add scheduling, logging, source validation and stakeholder sign-off.

**Synthetic result:** Variances are -10%, +25%, and undefined when target is zero. The undefined ratio is kept as NULL, not silently converted to zero.

## 05 Supplier and operations analytics

**Experience context:** Operational, supplier and cost analytics in a UK manufacturing environment.

**Business question:** Which supplier shows service or cost performance that warrants follow-up?

**Design:** One row per delivery; quantity-weighted fill rate, delivery-level on-time rate, received cost. Constraints reject impossible quantities. Supplier cost comparison needs like-for-like product mix; no claim that this example measures supplier savings.

**Synthetic result:** S1 fill rate 93.33%, on-time delivery rate 50%, received cost 700 across two deliveries; S2 fill rate and on-time rate 100% across one delivery, cost 480. Sample is intentionally tiny; no statistical or real supplier inference.

## Evidence and limitations

- [Reproducible Python + SQL demo and tests](demo.py).
- Original employer architecture, confidential business outcomes and production SLA are not disclosed. The synthetic output values must never be represented as actual employer KPIs.
- Experience context follows high-level professional profile summaries; individual ownership, dates and quantifiable impact should be verified with the candidate.
- Suggested cloud stack, dbt/ETL designs and Power BI views are interview discussion or future implementation ideas, not executed deployments.
- Portfolio entry points: [Professional website](https://thodoan0208.github.io/#work) · [Engineering & BI portfolio](../README.md) · [Marketing & Product Analytics](https://github.com/thodoan0208/product-marketing-analytics) · [Data Science & AI](https://github.com/thodoan0208/data-science-ai-portfolio).

## Consulting scope

Available to discuss scoped dashboard delivery, SQL reporting automation, reconciliation and data quality checks, and commercial/product analytics. Agree metric definitions, data access, deliverables, acceptance criteria and payment milestones before starting. Sample work uses only synthetic or authorised client data.
