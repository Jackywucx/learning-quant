# use 'and' 'or'
age_0 = 22
age_1 = 18
print(age_0 >=21 and age_1 >=21)
print(age_0 >=21 or age_1 >=21)

# use 'in' 'not in'
requested_toppings = ['mushrooms', 'onions', 'pineapple']
print('mushrooms' in requested_toppings)
print('pepperoni' in requested_toppings)

banned_users = ['andrew', 'carolina', 'david']
user = 'marie'
if user not in banned_users:
    print(user.title() + ", you can post a response if you wish.")