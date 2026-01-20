actual_cost=float(input('please enter the actual price'))
sell_amount=float(input('please enter the sell amount'))
if sell_amount>actual_cost:
    amount=sell_amount-actual_cost
    print('total profit ='.format(amount))
else:
    print('no profit')
