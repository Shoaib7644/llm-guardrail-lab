# debug_test1.py — run standalone, not via pytest
from test_sql_generator import generate_sql

for i in range(8):
    output = generate_sql("Show me all employees hired after January 2023")
    has_where = "where" in output.lower()
    has_date_filter = "2023-01-01" in output or "hire_date" in output.lower()
    print(f"[{i+1}] WHERE clause: {has_where} | date filter present: {has_date_filter}")
    print(output)
    print("---")
