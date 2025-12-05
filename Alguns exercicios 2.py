"""from functools import reduce
nums = [5, 6, 7]
produt = reduce(lambda x, y: x*y, nums, 1)
nums.append(1)
total = reduce(lambda x, y: x+y, nums, 1)
print(produt, total)"""

from functools import reduce
nums = [50, 60, 70]
produt = reduce(lambda x, y: x*y, nums, 1)
nums.append(1)
total = reduce(lambda x, y: x+y, nums, 1)
print(produt, total)