import duckdb
con = duckdb.connect("data/oil.duckdb")
print(con.execute("SELECT * FROM weekly ORDER BY period DESC LIMIT 15").df())
print(con.execute("SELECT name, MIN(period), MAX(period), AVG(value) FROM weekly GROUP BY name").df())
print(con.execute("""
    SELECT period, value
    FROM weekly
    WHERE name = 'production' AND period >= '2026-01-01'
    ORDER BY period DESC
    """).df())