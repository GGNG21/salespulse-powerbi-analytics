# SalesPulse — Retail Sales Analytics

An interactive Power BI dashboard designed to analyze retail sales, profitability, regional performance, and product trends using synthetic data.

## Dashboard

![Sales Overview](screenshots/dashboard-overview.png)

## Features

- Interactive filters by region, category, channel, and month.
- Sales and profitability KPIs.
- Monthly sales trend analysis.
- Regional sales comparison.
- Product performance analysis.
- Reset filters button.
- 12 DAX measures, including a visual formatting measure.

## Data Model

The project uses a star schema consisting of one fact table
and three dimension tables.

![Data Model](screenshots/data-model.png)

## Technologies

- Microsoft Power BI Desktop
- Power Query (M)
- DAX
- Python
- CSV

## Dataset

The dataset contains synthetic retail sales records for 2025.

| Metric | Result |
|---|---:|
| Orders | 1,200 |
| Units Sold | 3,823 |
| Net Sales | $100,497.90 |
| Gross Profit | $57,161.90 |
| Gross Margin | 56.88% |

## Interactive Filtering

![Filtered Dashboard](screenshots/dashboard-filtered.png)

## Getting Started

1. Clone or download this repository.
2. Open SalesPulse.pbix in Power BI Desktop.
3. Update the CSV source paths if necessary.
4. Explore the dashboard using the available filters.

## Project Purpose

This personal portfolio project demonstrates data
transformation, dimensional modeling, DAX calculations,
data visualization, and interactive reporting.

All data is synthetic and does not represent a real business.