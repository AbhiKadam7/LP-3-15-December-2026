def FractionalKP(capacity,items):

    items.sort(key=lambda x:x[1]/x[0],reverse=True)

    maxprofit=0
    selected=[]
    for weight,profit in items:
        if capacity==0:
          break
        
        if weight<=capacity:
            maxprofit+=profit
            capacity-=weight
            selected.append((weight,profit,1))

        else :
            fraction=capacity/weight
            maxprofit+=fraction*profit
            capacity=0
            selected.append((weight,profit,fraction))
    return maxprofit,selected
        
n=int(input("Enter the Number of Items"))
items=[]
for i in range(n):
    weight=int(input("Enter the weight"))
    profit=int(input("Enter the profit"))
    items.append([weight,profit])

capacity=50
maxprofit,selected=FractionalKP(capacity,items)

print(maxprofit)

for weight ,profit,fraction in selected:
    print("Weight:",weight)
    print("Profit:",profit)
    print("Fraction:",fraction)
            