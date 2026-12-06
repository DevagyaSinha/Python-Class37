def total_profit(n):
    prices=[1,n,1,n,1]
    profit=0
    for i in range(1,len(prices)):
        if prices[i]>prices[i-1]:
            profit+=prices[i]-prices[i-1]
    return profit

input("total_profit(n) sums the upswing in prices")
print("total_profit(5)=",total_profit(5))
print("total_profit(4)=",total_profit(4))

n=int(input('enter a value for n'))
print('total_profit(n)',total_profit(n))