'''An online store calculates shipping using these rules:

Orders over $200 → Free Shipping
Orders between $100 and $200 (inclusive) → Shipping costs $15
Orders below $100:
Premium customer → Shipping costs $10
Regular customer → Shipping costs $25
Input
order_amount
premium_customer

Example:

85
true
Output
Shipping Cost: $10'''

order_amount = 85
premium_customer = True

if (order_amount > 200):
    shipping_cost = 0
elif ( order_amount >= 100 and order_amount <= 200):
    shipping_cost = 15
else: 
    if (premium_customer):
        shipping_cost = 10
    else:
        shipping_cost = 25

print(f'Shipping cost: ${shipping_cost}')        