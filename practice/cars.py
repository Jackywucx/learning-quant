cars = ['bmw', 'audi', 'toyota', 'subaru']

# temporary sorted list
print("temporary sorted list:")
print(sorted(cars))
print('look,the original list is still here:')
print(cars)

# permanent sorted list
cars.sort()
print('\npermanent sorted list:')
print(cars)

# reverse the order of the list
cars.reverse()
print('\nreverse the order of the list:')
print(cars)

# find the length of the list
print(f'\nthe length of the list is:{len(cars)}')

