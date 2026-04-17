import os
from python_calamine import CalamineWorkbook


def read_data(file_path, sheet_name, row, col):
    """
        Author Name: Tejesh
        Method Name: read_data
        Method Description: Reads data from a specific Excel cell using row and column indices.
                            It handles both numeric column indices and alphabetical column letters.
        Parameters:
                    file_path (str): The system path to the Excel (.xlsx) file.
                    sheet_name (str): The name of the worksheet to read from.
                    row (int/str): The row number to access.
                    col (int/str): The column index (e.g., 1) or column letter (e.g., 'A').
        Return Type: Any (Returns the cell value as a string/number, or an empty string if not found).
    """
    if not os.path.exists(file_path):
        print(f"File Error: {file_path} not found.")
        return ""

    try:
        workbook = CalamineWorkbook.from_path(file_path)

        if sheet_name not in workbook.sheet_names:
            print(f"Sheet Error: {sheet_name} not found.")
            return ""

        sheet_data = workbook.get_sheet_by_name(sheet_name).to_python(skip_empty_area=False)

        if isinstance(col, str) and not col.isdigit():
            col_index = 0
            for char in col.upper():
                col_index = col_index * 26 + (ord(char) - ord('A') + 1)
            col_index -= 1
        else:
            col_index = int(col) - 1

        row_index = int(row) - 1

        if row_index < len(sheet_data) and col_index < len(sheet_data[row_index]):
            value = sheet_data[row_index][col_index]
            return str(value) if value is not None else ""

        return ""

    except Exception as e:
        print(f"Read Error: {e}")
        return ""