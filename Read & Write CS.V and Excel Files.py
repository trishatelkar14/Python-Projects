

# Read data from CSV

import pandas as pd

csv_data = pd.read_csv("C:/Users/trish/OneDrive/Music/OneDrive/Desktop/py/filehanding/file1.txt", sep='\t', engine='python')
print("TXT Data:")
print(csv_data)

# Write to Excel
csv_data.to_excel("data_output.xlsx", index=False)

# Read back from Excel
excel_data = pd.read_excel("data_output.xlsx")
print("\nExcel Data:")
print(excel_data)
