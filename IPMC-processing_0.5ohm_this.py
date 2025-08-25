import pandas as pd
import os
from datetime import datetime
from glob import glob

def convert_keithley_usb(filename):
    # Load data (skip metadata)
    df = pd.read_csv(filename, skiprows=8)

    # Drop incomplete rows
    df.dropna(inplace=True)

    # Rename columns
    df.columns = ['Time_s', 'CH102', 'CH111', 'CH112', 'CH101']

    # Apply conversions
    voltage_102 = 20 * df['CH102']
    voltage_101 = 20 * df['CH101']
    current_101 = voltage_101 / 0.5
    distance_mm = 12.544 * (df['CH111'] - 1.951)

    # Build new DataFrame
    df_converted = pd.DataFrame({
        'Time_s': df['Time_s'].round(2),
        'InputV_V (CH102)': voltage_102.round(2),
        'Temp_C (CH112)': df['CH112'].round(2),
        'Distance_mm (CH111)': distance_mm.round(2),
        'OutputCur_A (CH101/0.5Ω)': current_101.round(2),
    })

    # Save with timestamp
    base_name = os.path.splitext(os.path.basename(filename))[0]
    timestamp = datetime.now().strftime('%H%M')
    output_name = f"{base_name}-conv_{timestamp}.xlsx"
    df_converted.to_excel(output_name, index=False)

    print(f"[SUCCESS] Saved to {output_name}")

if __name__ == "__main__":
    matches = glob("sensing_*.csv")
    if not matches:
        print("[ERROR] No file like 'sensing_*.csv' found in this folder.")
    else:
        for file in matches:
            print(f"[INFO] Converting: {file}")
            convert_keithley_usb(file)