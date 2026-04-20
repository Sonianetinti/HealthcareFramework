from openpyxl import load_workbook

def get_excel_data(file_path, sheet_name):
    workbook = load_workbook(file_path, read_only=True)
    sheet = workbook[sheet_name]

    data = []

    for row in sheet.iter_rows(min_row=2, values_only=True):
        data.append({
            "username": row[0],
            "password": row[1],
            "expected": row[2]
        })

    workbook.close()

    return data   # 🔥 MUST be present

