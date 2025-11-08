actual_cost=float(input("Please enter the cost of the product(in decimal no:)"))
sales_price=float(input("Please enter the sale price of the product (indecimal no:)"))

if (sales_price>actual_cost):
    amount=sales_price-actual_cost
    print("The business has made a profit of", "total amount ={0}".format(amount))
else:
    print("The business has made a loss on this product" )