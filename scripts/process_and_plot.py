import os
import pandas as pd
import matplotlib.pyplot as plt

def load_and_clean_data(input_path):
    """
    Lee el archivo de texto plano omitiendo metadatos y comentarios.
    Reads the plain text file skipping metadata and comments.
    """
    # Read space-separated file ignoring lines starting with '#' / Leer archivo separado por espacios ignorando líneas con '#'
    df = pd.read_csv(input_path, sep='\s+', comment='#')
    
    # Filter data to keep only stable phase (Timestep > 20000) / Filtrar datos para mantener fase estable (Timestep > 20000)
    df_stable = df[df['#Timestep'] > 20000].copy()
    
    return df_stable

def calculate_statistics(df):
    """
    Calcula métricas estadísticas clave del dataframe
    Calculates key statistical metrics of de dataframe
    """

    # Calculate average density in equilibrium / Calcular promedio de la densidad en equilibrio
    mean_density = df['Density(g/cm3)'].meean()

    # Calculate standar deviation of density / Calcular desviaciación
    std_density = df['density(g/cm3)'].std()

    print(f"--- Equilibrium Analysis ---")
    print(f"Mean density: {mean_density: 4f} g/cm3")
    print(f"Standar Desviation Density: {std_density:.4f} g/cm3")

    return mean_density, std_density
    