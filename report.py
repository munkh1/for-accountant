import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Excel файлуудыг унших
sales = pd.read_excel("sales.xlsx")
expenses = pd.read_excel("expenses.xlsx")

# Огноо багана datetime64 болгох
sales['DATE'] = pd.to_datetime(sales['DATE'])

# Өдөр + бүтээгдэхүүнээр бүлэглэж нийлбэр гаргах
grouped = sales.groupby(['DATE', 'FUEL_TYPE']).sum()[['LITERS', 'PRICE']].reset_index()

# Зардлын нийт
total_expenses = expenses['AMOUNT'].sum()

# Орлого, ашиг
total_income = sales['PRICE'].sum()
profit = total_income - total_expenses

# PDF үүсгэх
c = canvas.Canvas("daily_product_report.pdf", pagesize=A4)
c.setFont("Helvetica-Bold", 16)
c.drawString(100, 800, "Шатахуун түгээх станцын өдөр тутмын тайлан")

c.setFont("Helvetica", 12)
c.drawString(50, 770, f"Нийт орлого: {total_income:,}₮")
c.drawString(50, 750, f"Нийт зардал: {total_expenses:,}₮")
c.drawString(50, 730, f"Ашиг: {profit:,}₮")

c.drawString(50, 700, "Борлуулалт (өдөр + бүтээгдэхүүнээр ангилсан):")
y = 680

for _, row in grouped.iterrows():
    date_str = row['DATE'].strftime('%Y-%m-%d')
    text = f"{date_str} | {row['FUEL_TYPE']} - {row['LITERS']} литр, {row['PRICE']:,}₮"
    c.drawString(50, y, text)
    y -= 20
    if y < 50:  # шинэ хуудас
        c.showPage()
        c.setFont("Helvetica", 12)
        y = 800

c.save()
print("✅ Тайлан 'daily_product_report.pdf' нэртэйгээр хадгалагдлаа.")
