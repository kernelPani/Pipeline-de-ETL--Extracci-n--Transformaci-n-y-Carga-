import polars as pl
from scripts.extract import extract_sales_data
from scripts.transform import transform_data
import os

def test():
    print("--- TESTING PIPELINE WITH REAL DATA ---")
    df = extract_sales_data()
    if df is None:
        print("FAILED: No data extracted.")
        return

    print(f"Extracted Schema: {df.columns}")
    
    # Verificar columnas críticas
    required = ["date", "product_id", "product_name", "unit_price", "quantity", "total_amount"]
    missing = [c for c in required if c not in df.columns]
    
    if missing:
        print(f"FAILED: Missing critical columns: {missing}")
        # Intentar diagnóstico de por qué falló el mapeo
        return

    try:
        cleaned, product_metrics, kpis = transform_data(df)
        print("SUCCESS: Data transformed.")
        print(f"Total revenue calculated: {kpis.filter(pl.col('metric')=='Total Revenue').select('value').to_series()[0]}")
    except Exception as e:
        print(f"FAILED during transformation: {e}")

if __name__ == "__main__":
    test()
