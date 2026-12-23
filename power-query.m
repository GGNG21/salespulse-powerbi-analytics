// Optional Power Query templates. Create a Text parameter named DataFolder,
// pointing to this project's data directory (no trailing separator is required).
// Create FOUR blank queries with the names below. Paste each let/in block separately.

// DimProduct
let
    Source = Csv.Document(File.Contents(DataFolder & "\\DimProduct.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"ProductID", type text}, {"Product", type text}, {"Category", type text}}, "en-US")
in Types

// DimRegion
let
    Source = Csv.Document(File.Contents(DataFolder & "\\DimRegion.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"RegionID", type text}, {"Region", type text}}, "en-US")
in Types

// DimDate
let
    Source = Csv.Document(File.Contents(DataFolder & "\\DimDate.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Date", type date}, {"Year", Int64.Type}, {"MonthNumber", Int64.Type}, {"Month", type text}, {"YearMonth", type text}}, "en-US")
in Types

// FactSales
let
    Source = Csv.Document(File.Contents(DataFolder & "\\FactSales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"OrderID", type text}, {"Date", type date}, {"ProductID", type text}, {"RegionID", type text}, {"Channel", type text}, {"Quantity", Int64.Type}, {"UnitPrice", Currency.Type}, {"UnitCost", Currency.Type}, {"Discount", type number}}, "en-US")
in Types
