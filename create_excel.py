import openpyxl

workbook = openpyxl.Workbook()
sheet = workbook.active

# Header row
sheet["A1"] = "username"
sheet["B1"] = "password"
sheet["C1"] = "expected"

# Test data
sheet["A2"] = "tomsmith"
sheet["B2"] = "SuperSecretPassword!"
sheet["C2"] = "You logged into a secure area!"

sheet["A3"] = "wronguser"
sheet["B3"] = "wrongpassword"
sheet["C3"] = "Your username is invalid!"

sheet["A4"] = "tomsmith"
sheet["B4"] = "wrongpassword"
sheet["C4"] = "Your password is invalid!"

workbook.save("test_data.xlsx")
print("Excel file created!")