"""
Utilidades para generacion y carga de datos pesqueros.

Este modulo proporciona funciones simplificadas para generar
datos sinteticos de pesquerias para uso educativo.
"""

import numpy as np
import pandas as pd
from typing import Tuple, Optional


def generar_datos_pesqueros(n_samples: int = 500, seed: int = 42) -> pd.DataFrame:
    """
    Genera datos sinteticos de pesquerias para el curso.

    Los datos simulan variables ambientales, operativas y economicas
    tipicas de la industria pesquera, con una variable objetivo
    que indica si la operacion es sostenible o no.

    Parametros:
    -----------
    n_samples : int
        Numero de muestras a generar (default: 500)
    seed : int
        Semilla para reproducibilidad (default: 42)

    Retorna:
    --------
    pd.DataFrame
        DataFrame con las siguientes columnas:
        - SST_C: Temperatura superficial del mar (Celsius)
        - Salinity_ppt: Salinidad (partes por mil)
        - Chlorophyll_mg_m3: Clorofila-a (mg/m3)
        - pH: pH del agua
        - Fleet_Size: Numero de embarcaciones
        - Fishing_Effort_hours: Horas de esfuerzo pesquero
        - Fuel_Consumption_L: Consumo de combustible (litros)
        - Fish_Price_USD_ton: Precio del pescado (USD/tonelada)
        - Fuel_Price_USD_L: Precio del combustible (USD/litro)
        - Operating_Cost_USD: Costo operativo (USD)
        - CPUE: Captura por unidad de esfuerzo (calculada)
        - Sustainable: Variable objetivo (0=No sostenible, 1=Sostenible)

    Ejemplo:
    --------
    >>> from data.utils import generar_datos_pesqueros
    >>> df = generar_datos_pesqueros(n_samples=100)
    >>> print(df.shape)
    (100, 12)
    >>> print(df['Sustainable'].value_counts())
    """
    np.random.seed(seed)

    # Variables ambientales
    # Basadas en rangos tipicos oceanograficos
    sst = np.random.uniform(15, 30, n_samples)  # Temperatura del mar
    salinity = np.random.uniform(30, 40, n_samples)  # Salinidad
    chlorophyll = np.random.exponential(2, n_samples) + 0.1  # Clorofila (log-normal aproximado)
    chlorophyll = np.clip(chlorophyll, 0.1, 15)  # Limitar valores extremos
    ph = np.random.normal(8.1, 0.2, n_samples)  # pH oceanico
    ph = np.clip(ph, 7.5, 8.5)

    # Variables operativas
    fleet_size = np.random.randint(10, 300, n_samples)
    fishing_effort = np.random.uniform(100, 3000, n_samples)
    fuel_consumption = fleet_size * np.random.uniform(30, 80, n_samples)

    # Variables economicas
    fish_price = np.random.uniform(800, 4000, n_samples)
    fuel_price = np.random.uniform(0.8, 2.0, n_samples)
    operating_cost = fuel_consumption * fuel_price + fleet_size * np.random.uniform(100, 500, n_samples)

    # Calcular CPUE (Captura por Unidad de Esfuerzo)
    # CPUE depende de la productividad (clorofila) y la temperatura
    base_cpue = chlorophyll * 50 / (1 + np.exp((sst - 25) / 5))
    cpue = base_cpue * np.random.uniform(0.7, 1.3, n_samples)
    cpue = np.clip(cpue, 0.1, 500)

    # Calcular puntuacion de sostenibilidad
    # Una operacion es sostenible si:
    # - CPUE es alta (buena productividad)
    # - Esfuerzo pesquero no es excesivo
    # - Flota no es demasiado grande
    # - Condiciones ambientales son favorables

    sustainability_score = (
        0.3 * (cpue / cpue.max()) +  # CPUE normalizado
        0.25 * (1 - fishing_effort / fishing_effort.max()) +  # Menor esfuerzo = mejor
        0.2 * (1 - fleet_size / fleet_size.max()) +  # Menor flota = mejor
        0.15 * (chlorophyll / chlorophyll.max()) +  # Mayor productividad = mejor
        0.1 * (1 - np.abs(sst - 22) / 15)  # Temperatura optima ~22C
    )

    # Agregar ruido
    sustainability_score += np.random.normal(0, 0.08, n_samples)

    # Convertir a binario (umbral: 0.45)
    sustainable = (sustainability_score > 0.45).astype(int)

    # Crear DataFrame
    df = pd.DataFrame({
        'SST_C': np.round(sst, 2),
        'Salinity_ppt': np.round(salinity, 2),
        'Chlorophyll_mg_m3': np.round(chlorophyll, 2),
        'pH': np.round(ph, 2),
        'Fleet_Size': fleet_size,
        'Fishing_Effort_hours': np.round(fishing_effort, 1),
        'Fuel_Consumption_L': np.round(fuel_consumption, 1),
        'Fish_Price_USD_ton': np.round(fish_price, 2),
        'Fuel_Price_USD_L': np.round(fuel_price, 2),
        'Operating_Cost_USD': np.round(operating_cost, 2),
        'CPUE': np.round(cpue, 2),
        'Sustainable': sustainable
    })

    return df


def cargar_ejemplo() -> pd.DataFrame:
    """
    Carga un dataset de ejemplo precargado.

    Util para pruebas rapidas sin esperar generacion de datos.

    Retorna:
    --------
    pd.DataFrame
        DataFrame con 500 muestras de datos pesqueros.

    Ejemplo:
    --------
    >>> from data.utils import cargar_ejemplo
    >>> df = cargar_ejemplo()
    >>> print(f"Muestras: {len(df)}")
    Muestras: 500
    """
    return generar_datos_pesqueros(n_samples=500, seed=42)


def dividir_datos(
    df: pd.DataFrame,
    target: str = 'Sustainable',
    test_size: float = 0.2,
    val_size: float = 0.1,
    seed: int = 42
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, pd.Series]:
    """
    Divide los datos en conjuntos de entrenamiento, validacion y prueba.

    Parametros:
    -----------
    df : pd.DataFrame
        DataFrame con los datos
    target : str
        Nombre de la columna objetivo
    test_size : float
        Proporcion para conjunto de prueba (default: 0.2)
    val_size : float
        Proporcion para conjunto de validacion (default: 0.1)
    seed : int
        Semilla para reproducibilidad

    Retorna:
    --------
    Tuple con (X_train, X_val, X_test, y_train, y_val, y_test)

    Ejemplo:
    --------
    >>> df = cargar_ejemplo()
    >>> X_train, X_val, X_test, y_train, y_val, y_test = dividir_datos(df)
    >>> print(f"Train: {len(X_train)}, Val: {len(X_val)}, Test: {len(X_test)}")
    """
    from sklearn.model_selection import train_test_split

    # Separar features y target
    X = df.drop(columns=[target])
    y = df[target]

    # Primera division: train+val vs test
    X_temp, X_test, y_temp, y_test = train_test_split(
        X, y, test_size=test_size, random_state=seed, stratify=y
    )

    # Segunda division: train vs val
    val_relative = val_size / (1 - test_size)
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=val_relative, random_state=seed, stratify=y_temp
    )

    return X_train, X_val, X_test, y_train, y_val, y_test


def discretizar_para_bayesiano(
    df: pd.DataFrame,
    columnas: Optional[list] = None,
    n_bins: int = 3
) -> pd.DataFrame:
    """
    Discretiza variables continuas para uso con Redes Bayesianas.

    Las redes bayesianas discretas requieren variables categoricas.
    Esta funcion convierte variables continuas en categorias:
    'Bajo', 'Medio', 'Alto'.

    Parametros:
    -----------
    df : pd.DataFrame
        DataFrame con variables continuas
    columnas : list, optional
        Lista de columnas a discretizar. Si es None, discretiza todas
        las columnas numericas excepto 'Sustainable'.
    n_bins : int
        Numero de bins (default: 3 -> Bajo, Medio, Alto)

    Retorna:
    --------
    pd.DataFrame
        DataFrame con variables discretizadas

    Ejemplo:
    --------
    >>> df = cargar_ejemplo()
    >>> df_disc = discretizar_para_bayesiano(df)
    >>> print(df_disc['SST_C'].unique())
    ['Bajo' 'Medio' 'Alto']
    """
    df_disc = df.copy()

    if columnas is None:
        columnas = df.select_dtypes(include=[np.number]).columns.tolist()
        if 'Sustainable' in columnas:
            columnas.remove('Sustainable')

    labels = ['Bajo', 'Medio', 'Alto'] if n_bins == 3 else [f'Q{i+1}' for i in range(n_bins)]

    for col in columnas:
        df_disc[col] = pd.qcut(
            df[col],
            q=n_bins,
            labels=labels,
            duplicates='drop'
        )

    # Convertir Sustainable a string si existe
    if 'Sustainable' in df_disc.columns:
        df_disc['Sustainable'] = df_disc['Sustainable'].map({0: 'No', 1: 'Si'})

    return df_disc


def resumen_datos(df: pd.DataFrame) -> None:
    """
    Muestra un resumen util del DataFrame.

    Parametros:
    -----------
    df : pd.DataFrame
        DataFrame a resumir

    Ejemplo:
    --------
    >>> df = cargar_ejemplo()
    >>> resumen_datos(df)
    """
    print("=" * 50)
    print("RESUMEN DEL DATASET")
    print("=" * 50)

    print(f"\nDimensiones: {df.shape[0]} filas x {df.shape[1]} columnas")

    print(f"\nColumnas:")
    for col in df.columns:
        dtype = df[col].dtype
        if dtype in ['int64', 'float64']:
            print(f"  - {col}: {dtype} (min={df[col].min():.2f}, max={df[col].max():.2f})")
        else:
            print(f"  - {col}: {dtype} ({df[col].nunique()} valores unicos)")

    print(f"\nValores faltantes: {df.isnull().sum().sum()}")

    if 'Sustainable' in df.columns:
        print(f"\nDistribucion de Sostenibilidad:")
        counts = df['Sustainable'].value_counts()
        for val, count in counts.items():
            label = "Sostenible" if val == 1 else "No sostenible"
            pct = count / len(df) * 100
            print(f"  - {label}: {count} ({pct:.1f}%)")

    print("=" * 50)


# Ejecutar ejemplo si se corre directamente
if __name__ == "__main__":
    print("Generando datos de ejemplo...")
    df = generar_datos_pesqueros(n_samples=100)
    resumen_datos(df)
    print("\nPrimeras 5 filas:")
    print(df.head())
