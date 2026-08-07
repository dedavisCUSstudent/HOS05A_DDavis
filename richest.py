income = {'Alice': 90000,
          'Bob': 100000,
          'Jeff': 200000,
          'Apiwat': 999998,
          'Stark': 999999}

highest = max(income, key = income.get)
print("The richest man on Earth:" , end='')
print(highest + ' with $' + str(income[highest]))

#Who has the lowest income?
lowest = min(income, key=income.get)
print("The poorest person on Earth:" , end=' ')
print(lowest + ' with $' + str(income[lowest]))