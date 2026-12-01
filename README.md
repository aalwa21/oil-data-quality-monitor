# oil-data-quality-monitor

Automated data quality checks on EIA weekly US petroleum data (Python, DuckDB, SQL)



\# How reliable are US weekly oil numbers?



The US Energy Information Administration (EIA) publishes weekly oil estimates, traders use for a read supply and demand, and those same estimates are later revised in monthly reports. So just how off is the data?



This project:

1\. Compares weekly (WPSR) vs revised monthly (PSM) figures by series

2\. Tracks the weekly "unaccounted-for crude oil" balancing item

3\. Runs SQL data quality checks and logs results to a dashboard



Tools: Python, DuckDB, SQL, Tableau

