
CostPrice = float(input(" Enter Cost price: "))
SellingPrice = float(input(" Enter Selling price: "))
Profit = SellingPrice - CostPrice
if Profit > 0:
    print("Profit is: ", Profit)
else:
    print("Loss is: ", abs(Profit)) 
