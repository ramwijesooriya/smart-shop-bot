import os
import pandas as pd
from reportlab.pdfgen import canvas

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# 1. Create Excel Inventory
data = {
    "product_id": ["P001", "P002", "P003"],
    "name": ["Nike Air Max", "Adidas Ultraboost", "Puma T-Shirt"],
    "price": [120, 180, 25],
    "stock": [15, 8, 50],
    "color": ["Red", "Black", "Blue"]
}
df = pd.DataFrame(data)
df.to_excel("data/inventory.xlsx", index=False)
print("Created data/inventory.xlsx")

# 2. Create Policy PDF
c = canvas.Canvas("data/policy.pdf")
c.drawString(100, 800, "Smart Shop Return Policy")
c.drawString(100, 780, "1. You can return items within 30 days.")
c.drawString(100, 760, "2. Items must be unworn with tags attached.")
c.drawString(100, 740, "3. Refunds processed to original payment method.")
c.save()
print("Created data/policy.pdf")