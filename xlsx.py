from openpyxl import Workbook

# Create a workbook and select the active worksheet
wb = Workbook()
ws = wb.active
ws.title = "People"

# Write headers
headers = ['Name', 'Age', 'Email', 'Active', 'Score', 'JoinDate', 'Notes']
ws.append(headers)

# Add data
data = [
    ['Alice', 30, 'alice@example.com', True, 95.5, '2022-01-15', None],
    ['Bob', 25, 'bob@example.com', False, 88.0, '2022-01-16', 'New hire'],
    ['Carol', 28, None, True, None, '2023-03-10', ''],
    ['David', None, 'david@example.com', False, 72.3, '2021-07-22', 'On leave'],
    ['Eve', 32, 'eve@example.com', True, 99.9, '2020-11-30', None],
]

for row in data:
    ws.append(row)

# Save as .xlsx
wb.save('people.xlsx')

print("✅ people.xlsx created successfully.")