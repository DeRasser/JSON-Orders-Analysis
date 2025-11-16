import json

with open('orders.json', 'r') as f:
    data = json.load(f)

info = data['orders']

total = 0
for ord in info:
    money = 0
    if ord["delivered"] == True:
        for itm in ord['items']:
            money += itm["quantity"] * itm["price"]
        total += money
    if money < 200:
        del ord["items"]
    if ord['delivered'] == True:
        ord['status'] = 'delivered'
    else:
        ord['status'] = 'pending'
    del ord['delivered']
    ord['total price'] = money

new_info = [ord for ord in info if ord['total price'] >= 200]

with open('report.json', 'w') as r:
    json.dump({"orders": new_info}, r, indent = 2)

print(f"The total price of all delivered orders is {total}")
