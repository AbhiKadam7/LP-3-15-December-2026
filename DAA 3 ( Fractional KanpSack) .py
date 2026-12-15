
# Fractional Knapsack using Greedy Method

n = int(input("Enter number of items: "))

weight = []
profit = []

for i in range(n):
    w = int(input("Enter weight: "))
    p = int(input("Enter profit: "))
    weight.append(w)
    profit.append(p)

capacity = int(input("Enter knapsack capacity: "))

# Calculate profit/weight ratio
ratio = []

for i in range(n):
    ratio.append(profit[i] / weight[i])

# Sort items by ratio in descending order
for i in range(n):
    for j in range(i + 1, n):
        if ratio[i] < ratio[j]:
            ratio[i], ratio[j] = ratio[j], ratio[i]
            weight[i], weight[j] = weight[j], weight[i]
            profit[i], profit[j] = profit[j], profit[i]

total_profit = 0

# Fill the knapsack
for i in range(n):
    if capacity >= weight[i]:
        total_profit += profit[i]
        capacity -= weight[i]
    else:
        total_profit += ratio[i] * capacity
        break

print("Maximum Profit =", total_profit)

# Complexity Analysis
print("Time Complexity: O(n^2)")
print("Space Complexity: O(n)")
