motorcycles = ['honda', 'yamaha', 'suzuki']
print('原始列表：：',motorcycles)

#替换元素 (modifying)
motorcycles[0] = 'ducati'
print('替换第一个元素后', motorcycles)

#追加元素(appending)
motorcycles.append('honda')
print('追加元素后', motorcycles)

#弹出元素(popping)
last_owned = motorcycles.pop()
print(f"我刚刚卖掉了：{last_owned.title()}")
print('after popping',motorcycles)
