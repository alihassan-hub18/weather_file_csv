import pandas as pd
import matplotlib.pyplot as plt
import sys

def run_weather_dashboard(file_path):
    print("--- Weather Dashboard Start Ho Raha Hai ---")
    
    # 1. File Load Karna
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("Error: File nahi mili. Path check karein.")
        return

    # 2. Data Check (Taake error na aaye)
    required_cols = ['temp_mean(c)', 'temp_max(c)']
    if not all(col in df.columns for col in required_cols):
        print(f"Error: File mein zaroori columns nahi hain. Check karein: {df.columns.tolist()}")
        return

    # 3. Graph Design
    plt.figure(figsize=(10, 6))
    
    # Plotting data
    plt.plot(df['temp_mean(c)'], label='Mean Temp (°C)', marker='o', linestyle='-', color='blue')
    plt.plot(df['temp_max(c)'], label='Max Temp (°C)', marker='x', linestyle='--', color='red')
    
    # Styling
    plt.title("🌤️ Weather Thermal Analysis 🌡️", fontsize=16)
    plt.xlabel("City/Data Point", fontsize=12)
    plt.ylabel("Temperature (°C)", fontsize=12)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    
    # 4. Result Show Karna
    print("Graph tayyar hai! Screen par dekhein...")
    plt.show()

# Execution
if __name__ == "__main__":
    run_weather_dashboard('Combined12.csv')