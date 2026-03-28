#!/usr/bin/env python3
"""
Convert CSV results to Excel with formatting
"""
import pandas as pd
from datetime import datetime

print("Converting CSV to Excel...")

# Read all CSV files
df_all = pd.read_csv('market_test_results_20260327_182551.csv')
df_indonesia = pd.read_csv('indonesia_test_20260327_182551.csv')
df_crypto = pd.read_csv('crypto_test_20260327_182551.csv')
df_us = pd.read_csv('us_stocks_test_20260327_182551.csv')

# Create Excel file with multiple sheets
excel_filename = f'market_test_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'

with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
    # Write each dataframe to a different sheet
    df_all.to_excel(writer, sheet_name='All Markets', index=False)
    df_indonesia.to_excel(writer, sheet_name='Indonesia Stocks', index=False)
    df_crypto.to_excel(writer, sheet_name='Cryptocurrency', index=False)
    df_us.to_excel(writer, sheet_name='US Stocks', index=False)
    
    # Create summary sheet
    summary_data = {
        'Category': ['Indonesian Stocks', 'Cryptocurrency', 'US Stocks', 'TOTAL'],
        'Tested': [len(df_indonesia), len(df_crypto), len(df_us), len(df_all)],
        'Successful': [
            len(df_indonesia[df_indonesia['Status'] == 'SUCCESS']),
            len(df_crypto[df_crypto['Status'] == 'SUCCESS']),
            len(df_us[df_us['Status'] == 'SUCCESS']),
            len(df_all[df_all['Status'] == 'SUCCESS'])
        ]
    }
    df_summary = pd.DataFrame(summary_data)
    df_summary['Success Rate'] = (df_summary['Successful'] / df_summary['Tested'] * 100).round(1).astype(str) + '%'
    df_summary.to_excel(writer, sheet_name='Summary', index=False)

print(f"✓ Excel file created: {excel_filename}")
print(f"✓ Sheets: Summary, All Markets, Indonesia Stocks, Cryptocurrency, US Stocks")
