# Semantic model

Three dimensions filter one fact table (single-direction, one-to-many, active).

| Dimension side (1) | Fact side (*) |
|---|---|
| DimDate[Date] | FactSales[Date] |
| DimProduct[ProductID] | FactSales[ProductID] |
| DimRegion[RegionID] | FactSales[RegionID] |

`FactSales` grain: one unique order / one product line. Returns, taxes, shipping, operating expenses and inventory are not simulated. Gross profit is not net income. Sales are USD.

Data types: OrderID, ProductID, RegionID, Channel, Product, Category, Region, Month, YearMonth = text; Date = date; Year, MonthNumber, Quantity = whole number; UnitPrice, UnitCost = fixed decimal number; Discount = decimal number.

Each date in DimDate is unique and covers the whole 2025 calendar year. Mark DimDate as a date table; select Date. Sort Month by MonthNumber and use YearMonth for a chronological X-axis. Hide foreign keys from report view if desired.
