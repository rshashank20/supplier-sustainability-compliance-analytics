// Power Query (M) — example for environmental_performance; repeat per table.
// Replace the folder path with your local clone path.
let
    Source = Csv.Document(File.Contents("C:\repo\powerbi\data_model\environmental_performance.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"supplier_id", type text}, {"month", type text},
        {"electricity_kwh", type number}, {"renewable_electricity_kwh", type number},
        {"water_m3", type number}, {"waste_generated_kg", type number},
        {"waste_recycled_kg", type number}, {"hazardous_waste_kg", type number},
        {"production_output", type number}, {"environmental_incidents", Int64.Type}}),
    MonthDate = Table.AddColumn(Types, "month_date",
        each Date.FromText([month] & "-01"), type date)
in
    MonthDate
