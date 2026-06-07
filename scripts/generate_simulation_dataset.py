import os
import numpy as np
import pandas as pd

def generate_simulation_dataset():
    """
    ES: Genera un conjunto de datos simulados de dinámica molecular y los guarda en un archivo de texto.
    EN: Generates a simulated molecular dynamics dataset and saves it into a text file.
    """
    # Define time steps for the simulation / Definir pasos de tiempo para la simulación
    timesteps = np.arange(0, 100000, 100)
    
    # Generate physical data with normal noise / Generar datos físicos con ruido normal
    density = 1.02 + np.random.normal(0, 0.004, size=len(timesteps))
    
    # Simulate energy decay towards equilibrium / Simular decaimiento de energía hacia el equilibrio
    potential_energy = -4500 - (800 / (1 + np.exp(-timesteps/4000))) + np.random.normal(0, 12, size=len(timesteps))
    
    # Structure data into a DataFrame / Estructurar datos en un DataFrame
    df_simulacion = pd.DataFrame({
        '#Timestep': timesteps,
        'Potential_Energy(kcal/mol)': potential_energy,
        'Density(g/cm3)': density
    })
    
    # Define relative output path based on current workspace / Definir ruta de salida relativa según espacio de trabajo
    output_dir = 'data_raw'
    file_name = 'simulation_water_additives.txt'
    ruta_archivo = os.path.join(output_dir, file_name)
    
    # Create target directory if it does not exist / Crear directorio destino si no existe
    # exist_ok=True prevents errors if the folder already exists / exist_ok=True evita errores si la carpeta ya existe
    os.makedirs(output_dir, exist_ok=True)
    
    # Write DataFrame with scientific metadata headers / Escribir DataFrame con encabezados de metadatos científicos
    with open(ruta_archivo, 'w') as f:
        f.write("# PROJECT: ANID/FONDECYT 11240299\n")
        f.write("# INVESTIGATOR: Dr. Gonzalo R. Quezada\n")
        f.write("# SYSTEM: Water + Mineral Additives (Adsorption Equilibrium)\n")
        f.write("# COLUMNS: Timestep | Potential Energy (kcal/mol) | Density (g/cm3)\n")
        # Export data as string without index
        # Exportar datos como cadena de texto sin índice
        df_simulacion.to_string(f, index=False)
        
    print(f"Success: Dataset generated successfully at: {ruta_archivo}")

if __name__ == "__main__":
    # Execute primary logic block / Ejecutar bloque de lógica principal
    generate_simulation_dataset()