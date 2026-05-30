# tuple元组：不可变的列表，常用（）
dimensions = (200,50)
print("原始尺寸：")
print(dimensions)
print(dimensions[1])

# 1. 体验不可变特性（故意引发错误）
# 请取消下面这行代码的注释（删掉 #），运行看看会不会报错
#dimensions = 250

# 2. 体验重新赋值整个元组（合法操作）
dimensions = (400, 100)
print("\n修改后的尺寸:")
print(dimensions)

# 元组也可以像列表一样使用 for 循环
for dimension in dimensions:
    print(dimension)