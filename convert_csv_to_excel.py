import os
import pandas as pd

folder_location = input("Enter the folder location: ")

files = os.listdir(folder_location)
count = 0

for file in files:
    filename, extension = os.path.splitext(file)

    if extension.lower() == ".csv":
        csv_path = os.path.join(folder_location, file)
        excel_path = os.path.join(folder_location, filename + ".xlsx")

        try:
            df = pd.read_csv(csv_path)
        except UnicodeDecodeError:
            df = pd.read_csv(csv_path, encoding="latin1")

        if not os.path.exists(excel_path):
            df.to_excel(excel_path, index=False)
            print(f"Converted {file} → {filename}.xlsx")
            count += 1
        else:
            print(f"Skipped {file} (Excel file already exists)")

print(f"\nConverted {count} CSV files successfully.")
