import json
pricedefine = eval(input("Enter the price you want found:"))

with open('Fruit.json') as fruit:
    data = json.load(fruit)
    #print(data)
fruitname=[]
checklen = 0
for i in data:
    if i['price'] >= pricedefine:
        checklen += 1
        fruitname.append(i['name'])
fruitnamea = ' ' .join(fruitname)
print(checklen)
print(f"Total number of fruits {checklen} the fruit name is {fruitnamea}")