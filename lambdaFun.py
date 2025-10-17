# Lambda Funtion
# A lambda funtion is a anonymous funtion defined using lambda keyword.
# it  can have any number of arguments but only one expression
# Syntax
# lambda arguments: expression
square = lambda  x:x*x
print(square(5))

add=lambda x,y:x+y
print(add(2,3))

# 1️⃣ Using map()

# map() applies a function to all elements of an iterable and returns a map object.
nums=[1,2,3,4,5]
squared=list(map(lambda x:x**2,nums))
print(squared)

# 2️⃣ Using filter()
# filter() filters elements of an iterable based on a condition.
nums=[1,2,3,4,5,6]
even=list(filter (lambda x:x%2==0,nums))
print(even)

# 3️⃣ Using reduce()
# reduce() applies a function cumulatively to items of a sequence, reducing it to a single value.
from functools import reduce
nums = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, nums)
print(total)

# 4️⃣ Using sorted()
# sorted() can take a key function to sort elements in a custom way.
nums=[-5,2,-1,4]
sorted_nums = sorted(nums, key=lambda x: abs(x))
print(sorted_nums)