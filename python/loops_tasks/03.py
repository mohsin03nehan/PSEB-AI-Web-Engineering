''' Highest and lowest price
prices = [450, 1200, 300, 980, 75]
Find the highest and lowest price with a loop. Don’t use max() or min().'''

prices = [450, 1200, 300, 980, 75]

highest_price = prices[0]
lowest_price = prices[0]

for i in prices:
    if i > highest_price:
        highest_price = i

    if i < lowest_price:
        lowest_price = i

print("Highest Price :" , highest_price)
print("Lowest Price :" , lowest_price)


    