import polars as pl
import os

def diagnose():
    file_path = 'data/raw/Temporal.xlsx'
    if not os.path.exists(file_path):
        print(f"File {file_path} not found.")
        return

    print(f"Diagnosing {file_path}...")
    # Leer sin cabeceras para ver todo el contenido
    df = pl.read_excel(file_path)
    
    with open('excel_head.txt', 'w', encoding='utf-8') as f:
        f.write("COLUMNS:\n")
        f.write(str(df.columns) + "\n\n")
        f.write("FIRST 20 ROWS:\n")
        # Convertir a pandas temporalmente para formateo fácil o simplemente imprimir filas
        for row in df.head(20).rows():
            f.write(str(row) + "\n")

if __name__ == "__main__":
    diagnose()
