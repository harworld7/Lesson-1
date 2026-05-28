price = 100
discount = 5

def discounted(price, discount):
    price = abs(price)
    discount = abs(discount)
    if discount >= 100:
        price_with_discount = price
    else:    
        price_with_discount = price - (price * discount / 100) 
    print(price_with_discount) 

discounted(100, 10)