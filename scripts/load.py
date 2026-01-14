import sqlite3
import polars as pl

def load_to_sqlite(df_cleaned, df_product_metrics, df_kpis, db_path="sales_analytics.db"):
    print(f"Connecting to database: {db_path}...")
    conn = sqlite3.connect(db_path)
    
    try:
        # Cargamos los datos limpios
        # Polars no tiene .to_sql directamente como pandas, pero podemos convertir a pandas o usar flecha/SQL
        # Para simplicidad y dado que polars -> pandas es rápido para volumen moderado:
        df_cleaned.to_pandas().to_sql("fact_sales", conn, if_exists="replace", index=False)
        df_product_metrics.to_pandas().to_sql("dim_product_metrics", conn, if_exists="replace", index=False)
        df_kpis.to_pandas().to_sql("summary_kpis", conn, if_exists="replace", index=False)
        
        print("Data successfully loaded into SQLite.")
    except Exception as e:
        print(f"Error loading to SQLite: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    # Prueba rápida con datos vacíos si se corre solo
    print("Run main.py for full integration.")
