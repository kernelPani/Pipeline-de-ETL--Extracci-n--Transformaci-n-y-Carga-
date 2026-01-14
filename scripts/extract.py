import polars as pl
import os
import glob

def extract_sales_data(directory="data/raw"):
    # Buscamos archivos CSV y XLSX en el directorio de crudos
    csv_files = glob.glob(os.path.join(directory, "*.csv"))
    excel_files = glob.glob(os.path.join(directory, "*.xlsx"))
    all_files = csv_files + excel_files
    
    if not all_files:
        print("No CSV or Excel files found in directory.")
        return None
    
    print(f"Extracting data from {len(all_files)} files...")
    
    dfs = []
    for f in all_files:
        if f.endswith('.csv'):
            dfs.append(pl.read_csv(f))
        elif f.endswith('.xlsx'):
            # El archivo del usuario tiene metadatos en las primeras 2 filas
            # La fila 3 (índice 2) contiene los nombres de las columnas reales
            df_excel = pl.read_excel(f)
            
            # Detectar si es el formato de Multisystem (buscando 'Información' o 'Ventas' o similares)
            if any(token in str(df_excel.columns[0]) for token in ['Información', 'Ventas', 'Viajes']):
                print(f"Detected Multisystem Report Format in {os.path.basename(f)}")
                
                # Buscar la fila que contiene "Fecha" en las primeras 10 filas
                data_rows = df_excel.head(10).rows()
                header_idx = -1
                for i, row in enumerate(data_rows):
                    if any(cell and "Fecha" in str(cell) for cell in row):
                        header_idx = i
                        break
                
                if header_idx != -1:
                    print(f"Header found at row {header_idx + 2} (relative to data)")
                    # Extraer cabeceras y datos
                    header_row = [str(c).strip() for c in df_excel.row(header_idx)]
                    df_excel = df_excel.slice(header_idx + 1)
                    df_excel.columns = header_row
                
                # Mapear columnas de forma flexible (insensible a mayúsculas/minúsculas y espacios)
                normalized_cols = {c.lower(): c for c in df_excel.columns if c}
                
                mapping = {
                    "fecha": "date",
                    "clave": "product_id",
                    "descripción": "product_name",
                    "descripcion": "product_name",
                    "p. venta": "unit_price",
                    "cantidad": "quantity",
                    "importe": "total_amount",
                    "f. folio": "transaction_id"
                }
                
                rename_map = {}
                for norm_key, new_name in mapping.items():
                    if norm_key in normalized_cols:
                        rename_map[normalized_cols[norm_key]] = new_name
                
                if rename_map:
                    df_excel = df_excel.rename(rename_map)
                    # Seleccionar solo las que logramos mapear
                    needed_cols = [c for c in rename_map.values() if c in df_excel.columns]
                    df_excel = df_excel.select(needed_cols)
                    
                    # Forzar tipos consistentes antes de la concatenación
                    # Convertir IDs a strings y valores numéricos a float/int
                    cast_map = {}
                    if "transaction_id" in df_excel.columns: cast_map["transaction_id"] = pl.Utf8
                    if "product_id" in df_excel.columns: cast_map["product_id"] = pl.Utf8
                    if "unit_price" in df_excel.columns: cast_map["unit_price"] = pl.Float64
                    if "total_amount" in df_excel.columns: cast_map["total_amount"] = pl.Float64
                    if "quantity" in df_excel.columns: cast_map["quantity"] = pl.Float64 # Por si hay decimales
                    
                    df_excel = df_excel.with_columns([pl.col(k).cast(v) for k, v in cast_map.items()])
                
            dfs.append(df_excel)
    
    if not dfs:
        return None
        
    full_df = pl.concat(dfs)
    
    # Asegurar que todas las columnas finales tengan el tipo correcto (por si vienen de CSV)
    final_cast = {
        "transaction_id": pl.Utf8,
        "product_id": pl.Utf8,
        "unit_price": pl.Float64,
        "total_amount": pl.Float64,
        "quantity": pl.Float64
    }
    for col, dtype in final_cast.items():
        if col in full_df.columns:
            full_df = full_df.with_columns(pl.col(col).cast(dtype))
    
    print(f"Extraction successful. Columns: {full_df.columns}")
    print(f"Extracted {full_df.height} records total.")
    return full_df

if __name__ == "__main__":
    df = extract_sales_data()
    if df is not None:
        print(df.head())
