from pathlib import Path
import polars as pl

file1 = r"C:\miewmiew\Hackathon\Hack3\problem1_filter_transaction_price_1.parquet"
file2 = r"C:\miewmiew\Hackathon\Hack3\problem1_filter_transaction_price_2.parquet"

# สร้าง LazyFrame แล้วรวม
lazy1 = pl.scan_parquet(file1)
lazy2 = pl.scan_parquet(file2)

# รวบรวมผลจริง
df_all = pl.concat([lazy1, lazy2]).collect()

df_all.write_parquet(r"C:\miewmiew\Hackathon\Hack3\combined_transaction_price_lazy.parquet")
