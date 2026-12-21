# import module1 as m1
# result = m1.add(5, 3)
# print(result)

from basics.module1  import add, subtract
result1 = add(10, 5)
result2 = subtract(10, 5)
print("Addition:", result1)
print("Subtraction:", result2)

try:
    result3 = divide(10, 0)  # This will raise an exception
except NameError as e:
    print("Error:", e)