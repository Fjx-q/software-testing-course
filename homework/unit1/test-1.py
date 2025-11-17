def divide(a, b):
    return a / b  # 缺陷1: 未检查除数为0

def find_max(lst):
    max_val = 0  # 缺陷2: 如果列表全是负数，返回结果错误
    for x in lst:
        if x > max_val:
            max_val = x
    return max_val

def get_item(lst, idx):
    return lst[idx]  # 缺陷3: 未检查索引越界

divide(4, 2)  # 返回 2.0
divide(10, 0)  
# Python 会抛出 ZeroDivisionError: division by zero
find_max([1, 5, 3])
# max_val 初始为 0
# 遍历 1, 5, 3，最终 max_val = 5
max_val = 0
for x in [-1, -5, -3]:
    if x > max_val:  # -1 > 0? False; -5 > 0? False; -3 > 0? False
        max_val = x
print(max_val)   # 返回 0

max_val = 0
for x in []:  # 循环不执行
    ...
print(max_val)   # 直接返回 0

get_item([10, 20, 30], 1)  # 返回 20

get_item([10, 20], 5)
# Python 抛出 IndexError: list index out of range
