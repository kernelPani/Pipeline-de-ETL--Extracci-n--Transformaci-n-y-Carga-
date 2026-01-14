from scripts.extract import extract_sales_data
from scripts.transform import transform_data
from scripts.load import load_to_sqlite
import os

def run_pipeline():
    print("=== Pipeline ETL de Ventas Diarias INICIADO ===")
    
    # 1. Extracción
    raw_data = extract_sales_data()
    if raw_data is None:
        print("Pipeline aborted: No data found.")
        return
    
    # 2. Transformación
    cleaned_data, product_metrics, kpis = transform_data(raw_data)
    
    # 3. Carga en SQLite
    load_to_sqlite(cleaned_data, product_metrics, kpis)
    
    # 4. Exportar para el Dashboard (Visualización)
    from scripts.export_viz import export_for_visualization
    export_for_visualization(cleaned_data, product_metrics, kpis)
    
    print("=== Pipeline ETL de Ventas Diarias FINALIZADO ===")
    
if __name__ == "__main__":
    run_pipeline()
