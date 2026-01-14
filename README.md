# 🚀 Pipeline de ETL para Análisis de Ventas (Multisystem)

Este proyecto implementa un **Pipeline de Extracción, Transformación y Carga (ETL)** robusto y automatizado, diseñado específicamente para procesar reportes de ventas (formato Excel "Multisystem" y CSV estándar), limpiar los datos, calcular KPIs de negocio y visualizarlos en un Dashboard interactivo moderno.

## 📋 Características Principales

*   **Ingesta Inteligente**: Detecta automáticamente archivos `.xlsx` y `.csv` en la carpeta `data/raw`.
*   **Soporte "Multisystem"**: Algoritmo capaz de encontrar la cabecera real de los datos en reportes de Excel desordenados (donde la tabla no empieza en la fila 1) y renombrar columnas flexiblemente.
*   **Transformación de Alto Rendimiento**: Utiliza **Polars** para una limpieza y agregación de datos extremadamente rápida.
*   **Almacenamiento Estructurado**: Persistencia de datos limpios y métricas en una base de datos **SQLite** (`sales_analytics.db`).
*   **Dashboard Interactivo**: Incluye una aplicación web moderna (React + Vite) que consume los datos procesados para mostrar tendencias y rendimiento de productos.

---

## 🛠️ Estructura del Proyecto

```
.
├── 📂 data/
│   └── 📂 raw/              # 📥 Coloca aquí tus archivos .xlsx o .csv de entrada
├── 📂 scripts/              # ⚙️ Lógica del ETL
│   ├── extract.py           # Extracción y detección formato Multisystem
│   ├── transform.py         # Limpieza y generación de KPIs
│   ├── load.py              # Carga a SQLite
│   └── export_viz.py        # Generación de JSON para el dashboard
├── 📂 dashboard/            # 📊 Aplicación Web (Frontend)
│   ├── src/                 # Código React
│   └── public/data/         # Destino del JSON procesado
├── main.py                  # 🚀 Punto de entrada principal
└── sales_analytics.db       # 💾 Base de datos generada (SQLite)
```

---

## ⚙️ Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

1.  **Python 3.8+**: Para ejecutar el pipeline de datos.
2.  **Node.js & npm**: Para ejecutar el dashboard de visualización.

---

## 🚀 Instalación y Configuración

### 1. Configurar Entorno Python (Backend ETL)

Instala las dependencias necesarias. Se recomienda usar un entorno virtual.

```bash
# Instalar librerías requeridas
pip install polars pandas openpyxl xlsx2csv
```

> **Nota**: El proyecto utiliza `polars` para procesamiento y `openpyxl` para lectura de Excel.

### 2. Configurar Dashboard (Frontend)

Ve al directorio del dashboard e instala las dependencias de Node.

```bash
cd dashboard
npm install
```

---

## ▶️ Modo de Uso

### Paso 1: Cargar Datos
Coloca tus archivos de ventas (Excel exportado de Multisystem o CSV) en la carpeta:
`data/raw/`

### Paso 2: Ejecutar el Pipeline ETL
Desde la raíz del proyecto, ejecuta el script principal. Esto procesará los datos, actualizará la base de datos y generará el archivo JSON para el dashboard.

```bash
python main.py
```

Deberías ver una salida en consola indicando el progreso:
1.  *Extracting data...*
2.  *Starting transformation...*
3.  *Connecting to database...*
4.  *Exporting processed data...*

### Paso 3: Ver el Dashboard
Una vez finalizado el ETL, inicia el servidor de desarrollo del dashboard:

```bash
cd dashboard
npm run dev
```
Abre tu navegador en la dirección que aparece (usualmente `http://localhost:5173`) para ver tus métricas actualizadas.

---

## 📊 Detalles del Flujo de Datos

1.  **Extracción (`extract.py`)**:
    *   Busca la fila de encabezados real escaneando las primeras 10 filas del Excel.
    *   Mapea columnas como "F. Folio" -> `transaction_id`, "P. Venta" -> `unit_price`, etc.
    *   Unifica tipos de datos.

2.  **Transformación (`transform.py`)**:
    *   Elimina transacciones con precios negativos o nulos.
    *   Normaliza fechas a formato ISO.
    *   Calcula agregados: Ventas totales por producto, Ingresos totales, Ticket promedio.

3.  **Carga (`load.py`)**:
    *   Crea/Reemplaza tablas en `sales_analytics.db`:
        *   `fact_sales`: Detalle de ventas limpio.
        *   `dim_product_metrics`: Rendimiento por producto.
        *   `summary_kpis`: KPIs generales.

4.  **Visualización (`export_viz.py`)**:
    *   Transforma los DataFrames de Polars a un estructura JSON optimizada.
    *   Guarda el resultado en `dashboard/public/data/dashboard_data.json` para lectura estática inmediata por el frontend.
