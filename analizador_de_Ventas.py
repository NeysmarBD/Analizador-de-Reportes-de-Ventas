import pandas as pd
import matplotlib.pyplot as plt

def cargar_datos(ruta_archivo):
    """Carga los datos de ventas desde un archivo CSV."""
    try:
        datos = pd.read_csv(ruta_archivo)
        print("¡Datos cargados exitosamente!")
        return datos
    except Exception as e:
        print("Error al cargar los datos:", e)
        return None

def limpiar_datos(datos):
    """Limpia y preprocesa los datos."""
    print("\nLimpiando datos...")
    
    # Rellenar Valores Faltantes
    datos['Categoria_Producto'] = datos['Categoria_Producto'].fillna("Desconocido")
    datos = datos.dropna()

    # Convertir Columnas
    datos['Fecha'] = pd.to_datetime(datos['Fecha'])
    datos['Monto_Ventas'] = pd.to_numeric(datos['Monto_Ventas'], errors='coerce')
    
    # Añadir Nuevas Columnas
    datos['Año_Mes'] = datos['Fecha'].dt.to_period('M')
    if 'Cantidad' in datos.columns and 'Precio' in datos.columns:
        datos['Ingresos'] = datos['Cantidad'] * datos['Precio']
    
    print("¡Datos limpiados exitosamente!")
    return datos

def analizar_datos(datos):
    """Analiza y muestra información de los datos."""
    print("\n--- Información de Ventas ---")
    
    # Ventas Totales por Mes
    ventas_mensuales = datos.groupby('Año_Mes')['Monto_Ventas'].sum()
    print("\nVentas Mensuales:")
    print(ventas_mensuales)

    # Top 5 Productos por Ingresos
    if 'Ingresos' in datos.columns:
        top_productos = datos.groupby('Nombre_Producto')['Ingresos'].sum().sort_values(ascending=False).head(5)
        print("\nTop 5 Productos por Ingresos:")
        print(top_productos)
    
    # Visualizar Ventas Mensuales
    ventas_mensuales.plot(kind='bar', figsize=(10, 6), color='skyblue')
    plt.title("Ventas Mensuales")
    plt.xlabel("Mes")
    plt.ylabel("Ventas Totales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    print("¡Bienvenido al Analizador de Reportes de Ventas!")
    
    # Cargar Datos
    ruta_archivo = input("Ingrese la ruta al archivo CSV de ventas: ")
    datos = cargar_datos(ruta_archivo)
    if datos is None:
        return
    
    # Limpiar Datos
    datos = limpiar_datos(datos)
    
    # Analizar Datos
    analizar_datos(datos)

if __name__ == "__main__":
    main()

