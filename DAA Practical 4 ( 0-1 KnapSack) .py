def _01KP(W,weight,profit,n):    

  
    dp=[[ 0 for x in range(W+1)]for y in range(n+1)]
    for i in range(1,n+1):
        for w in range(1,W+1):
            if weight[i-1]<=w:
                dp[i][w]=max(dp[i-1][w],dp[i-1][w-weight[i-1]]+profit[i-1])
            else:
                 dp[i][w]=dp[i-1][w]

    w=W
    selected=[]

    for i in range(n,0,-1):
        if dp[i][w]!=dp[i-1][w]:
            selected.append(i-1)
            w-=weight[i-1]

    return dp[n][W], selected


    
n=5
weight=[10,40,50,32,18]
profit=[40,50,80,100,29]
W=50
maxprofit,selected =_01KP(W,weight,profit,n)
print(maxprofit)
            
print("Selected Items")
for item in selected:
    print(item)