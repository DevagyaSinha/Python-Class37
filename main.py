def max_profit(n):
    prices=list(range(n,0,-1))+list(range(1,n+1))
    min_price,profit=prices[0],0
    for p in prices[1:]:
        min_price=min(min_price,p)
        profit=max(profit,p-min_price)
    return profit

input("Max_profit(m) finds the best single buysell price")
print("maxprofit(5)=",max_profit(5))

n=int(input('enter a value for n'))
print('max_profit(n)',max_profit(n))