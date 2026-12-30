
import csv
from openpyxl import Workbook
from openpyxl.styles import Font

wb = Workbook()
ws = wb.active
ws.title = "Attendance"
ws.append(["S.No.", "Name", "Date", "Time", "Status"])

with open("attendance.csv") as f:
    rows = [r for r in csv.reader(f)
            if len(r) >= 3 and r[0].lower() != "name"]

for i, r in enumerate(rows, 1):
    ws.append([i, r[0], r[1], r[2], "Present"])

for cell in ws[1]:
    cell.font = Font(bold=True)
for col, width in zip("ABCDE", [8, 25, 15, 12, 12]):
    ws.column_dimensions[col].width = width

wb.save("attendance_report.xlsx")
print("Report Rrady")
