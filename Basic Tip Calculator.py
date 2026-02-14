bill=float(input("Enter your bill:"))
tip_percentage=float(input("Enter your tip percentage:"))
tip=bill*tip_percentage/100

total_bill=bill+tip
print("Your total bill is:",total_bill)
print("Your total tip is:",tip)