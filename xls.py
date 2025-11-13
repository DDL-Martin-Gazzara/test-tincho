import xlwt

# Create a new workbook and add a worksheet
workbook = xlwt.Workbook()
sheet = workbook.add_sheet('Sheet1')

# Write headers with diverse types
headers = ['Name', 'Age', 'Email', 'Member', 'Score', 'Birthday']
for col, header in enumerate(headers):
    sheet.write(0, col, header)

# Sample data with unique types
data = [
    ['Alice', 30, 'alice@example.com', True, 88.5, '1990-05-01'],
    ['Bob', 25, 'bob@example.com', False, None, '1985-11-23'],
    ['Carol', 28, 'carol@example.com', True, 92.0, '1992-07-15'],
]

# Write data rows
for row_idx, row in enumerate(data, start=1):
    for col_idx, value in enumerate(row):
        sheet.write(row_idx, col_idx, value)

# Save the workbook in the fixtures folder
workbook.save('people.xls')