import polars as pl

def transform_data(df):
    if df is None:
        return None
    
    print("Starting transformation phase...")
    
    # 1. Limpieza de inconsistencias
    # Eliminar registros con product_id nulo
    cleaned_df = df.filter(pl.col("product_id").is_not_null())
    
    # Eliminar registros con precios negativos o nulos
    cleaned_df = cleaned_df.filter(pl.col("unit_price") > 0)
    
    # Asegurar tipos de datos correctos
    # Intentamos primero el formato ISO, luego el formato observado en el Excel del usuario
    cleaned_df = cleaned_df.with_columns([
        pl.col("date").str.to_datetime(format="%Y-%m-%d %H:%M:%S", strict=False)
          .fill_null(pl.col("date").str.to_datetime(format="%d/%m/%y", strict=False)),
        pl.col("unit_price").cast(pl.Float64),
        pl.col("total_amount").cast(pl.Float64)
    ])
    
    print(f"Cleaned data: {cleaned_df.height} records remaining (dropped {df.height - cleaned_df.height} invalid rows).")
    
    # 2. Cálculo de métricas
    # Ventas totales por producto
    metrics_by_product = cleaned_df.group_by("product_name").agg([
        pl.col("total_amount").sum().alias("total_sales"),
        pl.col("quantity").sum().alias("total_quantity"),
        pl.col("unit_price").mean().alias("avg_unit_price")
    ]).sort("total_sales", descending=True)
    
    # KPIs Generales
    total_revenue = cleaned_df.select(pl.col("total_amount").sum()).to_series()[0]
    total_orders = cleaned_df.select(pl.col("transaction_id").n_unique()).to_series()[0]
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    kpi_summary = pl.DataFrame({
        "metric": ["Total Revenue", "Total Orders", "Average Order Value"],
        "value": [total_revenue, total_orders, avg_order_value]
    })
    
    return cleaned_df, metrics_by_product, kpi_summary

if __name__ == "__main__":
    from extract import extract_sales_data
    df = extract_sales_data()
    if df is not None:
        cleaned, product_metrics, kpis = transform_data(df)
        print("KPIs Summary:")
        print(kpis)
