items = [3, 6]
alias = items
alias[1] = 8
print(items, alias is items)
alias = [0]
print(items, alias)
