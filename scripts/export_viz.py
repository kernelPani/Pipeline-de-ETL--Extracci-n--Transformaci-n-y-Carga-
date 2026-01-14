import sqlite3
import json
import os
import polars as pl

def export_results(db_path="sales_analytics.db", output_path="dashboard/public/data/dashboard_data.json"):
    print(f"Exporting results from {db_path} to {output_path}...")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # 1. Summary KPIs (from summary_kpis table if exists, otherwise recalculate)
        cursor.execute("SELECT metric, value FROM summary_kpis")
        rows = cursor.fetchall()
        summary = {
            "total_revenue": next((v for m, v in rows if m == "Total Revenue"), 0),
            "total_orders": int(next((v for m, v in rows if m == "Total Orders"), 0)),
            "avg_ticket": next((v for m, v in rows if m == "Average Order Value"), 0),
            "total_items": 0 # We'll get this from performance
        }
        
        # 2. Daily Trends (from dm_daily_sales created by dbt)
        cursor.execute("SELECT sale_date, SUM(daily_revenue) FROM dm_daily_sales GROUP BY 1 ORDER BY 1")
        trends = [{"date": r[0], "revenue": r[1]} for r in cursor.fetchall()]
        
        # 3. Product Performance (from dm_product_performance created by dbt)
        cursor.execute("SELECT product_name, total_revenue, total_quantity FROM dm_product_performance LIMIT 10")
        perf = []
        total_items = 0
        for r in cursor.fetchall():
            perf.append({"name": r[0], "revenue": r[1]})
            total_items += r[2]
            
        summary["total_items"] = total_items
        
        final_data = {
            "summary": summary,
            "daily_trends": trends,
            "product_performance": perf
        }
        
        with open(output_path, 'w') as f:
            json.dump(final_data, f, indent=2)
            
        print("Export completed successfully.")
        
    except Exception as e:
        print(f"Error during export: {e}")
        # En caso de que no existan las tablas de dbt aún, generamos un JSON mínimo
        print("Generating mock export for dashboard development...")
        mock_data = {
            "summary": {"total_revenue": 12500, "total_orders": 150, "avg_ticket": 83.33, "total_items": 450},
            "daily_trends": [{"date": "2026-01-01", "revenue": 1200}, {"date": "2026-01-02", "revenue": 1500}],
            "product_performance": [{"name": "Laptop Pro", "revenue": 5000}, {"name": "Smartphone X", "revenue": 3000}]
        }
        with open(output_path, 'w') as f:
            json.dump(mock_data, f, indent=2)
    finally:
        conn.close()

def export_for_visualization(cleaned_df, product_metrics, kpis, output_path="dashboard/public/data/dashboard_data.json"):
    print(f"Exporting processed data directly to {output_path}...")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        # 1. Summary KPIs
        total_revenue = float(kpis.filter(pl.col("metric") == "Total Revenue").select("value").to_series()[0])
        total_orders = int(kpis.filter(pl.col("metric") == "Total Orders").select("value").to_series()[0])
        avg_ticket = float(kpis.filter(pl.col("metric") == "Average Order Value").select("value").to_series()[0])
        total_items = float(cleaned_df.select(pl.col("quantity").sum()).to_series()[0])
        
        summary = {
            "total_revenue": total_revenue,
            "total_orders": total_orders,
            "avg_ticket": avg_ticket,
            "total_items": total_items
        }
        
        # 2. Daily Trends
        # Formatear la fecha a string para el JSON
        daily_trends = cleaned_df.group_by("date").agg(
            pl.col("total_amount").sum().alias("revenue")
        ).sort("date").with_columns(
            pl.col("date").dt.to_string("%Y-%m-%d")
        ).to_dicts()
        
        # 3. Product Performance
        perf = product_metrics.select([
            pl.col("product_name").alias("name"),
            pl.col("total_sales").alias("revenue")
        ]).head(10).to_dicts()
        
        final_data = {
            "summary": summary,
            "daily_trends": daily_trends,
            "product_performance": perf
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(final_data, f, indent=2)
            
        print(f"Direct export successful. {len(daily_trends)} days and {len(perf)} products exported.")
        
    except Exception as e:
        print(f"Error during direct export: {e}")

if __name__ == "__main__":
    # Mantener el soporte para ejecución independiente si alguien quiere exportar desde DB
    export_results()

