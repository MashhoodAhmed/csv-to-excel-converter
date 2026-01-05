# CSV to Excel Converter (Python)

A simple Python script to batch convert CSV files into Excel (`.xlsx`) format.

The script scans a specified folder for CSV files and converts each one into an Excel file while safely handling encoding issues and avoiding overwrites.

## Features
- Converts all CSV files in a folder to Excel format
- Automatically handles encoding issues (`utf-8` and fallback to `latin1`)
- Skips files if the Excel version already exists
- Simple command-line interface

## Requirements
- Python 3.x

## Installation
Clone the repository:

git clone https://github.com/your-username/csv-to-excel-converter.git
cd csv-to-excel-converter

Install dependencies:
pip install -r requirements.txt

## Usage

Run the script using Python:
python convert_csv_to_excel.py

When prompted, enter the full path of the folder containing CSV files:

Enter the folder location: C:\Users\YourName\Documents\CSV_Files

## Example

### Input files:

sales.csv

users.csv

report.csv

### Output files:

sales.xlsx

users.xlsx

report.xlsx
