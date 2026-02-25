import openpyxl

# Load the original workbook
# original_wb = openpyxl.load_workbook('Financial Year Report22.xlsx', data_only=True)
original_wb = openpyxl.load_workbook('Vahan commercial RTO (2-02) new 2025-9-01-2025.xlsx', data_only=True)

# Create a new workbook to store only the values
new_wb = openpyxl.Workbook()

# Iterate over all the sheets in the original workbook
for sheet_name in original_wb.sheetnames:
    original_sheet = original_wb[sheet_name]
    
    # Create a corresponding sheet in the new workbook
    if sheet_name == original_wb.sheetnames[0]:
        new_sheet = new_wb.active
        new_sheet.title = sheet_name
    else:
        new_sheet = new_wb.create_sheet(title=sheet_name)
    
    # Copy only values (no formulas) from the original sheet to the new sheet
    for row in original_sheet.iter_rows(values_only=True):
        new_sheet.append(row)

# Optionally remove the default sheet created by openpyxl if it's empty
if 'Sheet' in new_wb.sheetnames and len(new_wb['Sheet'].rows) == 0:
    del new_wb['Sheet']

# Save the new workbook with all sheets containing values only
new_wb.save('New Vahan commercial RTO (2-02) new 2025-9-01-2025.xlsx')
# new_wb.save('Monthwise.xlsx')