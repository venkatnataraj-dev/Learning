# # # name = 'venkat';
# # # print(name+ " name ");
# # # a=9;
# # # if(a>5):
# # #     print(f"yes,{a} number is greater ")
# # # else:
# # #     print('no')
# # # arr=[1,6778,99,909,0]
# # # for i in arr:
# # #     print(i);
# # a=1
# # # while(a<=5):
# # #     if(a==3):
# # #          continue;
# # #     print(a)
# # #     a=a+1
   
# # fruits = ["Apple", "Banana", "Orange"]

# # # Add an element
# # fruits.append("Mango")


# # # Insert at a specific position
# # fruits.insert(1, "Grapes")

# # # Remove an element
# # fruits.remove("Banana")

# # # Remove the last element
# # fruits.pop()
# # print(fruits)

# # # # Get list length
# # print(len(fruits))

# # print(fruits)

# # numbers = [10, 20, 30, 40]

# # # print(numbers[0])      # First element
# # # print(numbers[-1])     # Last element
# # # print(numbers[-1:0:-1])    # Slicing
# # print(80 in numbers)   # Membership


# # numbers = {10, 20, 30}

# # # Add
# # numbers.add(30)
# # print(numbers)

# # # Remove
# # numbers.remove(20)

# # # Check element
# # print(30 in numbers)

# # print(numbers)

# student = {
#     "name": "John",
#     "age": 25
# }

# # Add new key
# student["city"] = "Chennai"

# # # Update value
# student["age"] = 26

# # # Get value safely
# # print(student.get("name"))

# # # Remove key
# student.pop("age")

# # # Get all keys
# print(student.keys())

# # # Get all values
# print(student.values())

# # # Get key-value pairs
# print(student.items())
# print (student)


# new_list = [expression for item in iterable]

# a = [1, 2, 3, 4, 5]
# b= [x**2 for x in a if x % 2 = 0]
# print(b)


# def test(name):
#     print(f"Hello, {name}!")

# test("Alice")

# name = lambda name: name ** 2
# print(name(5))

# a= 345.89
# b = str(a)
# print(type(b))


# list1 = [1, 2, 3, 4, 5,"hhj"]
# copy=list1.copy()
# print(copy)
# print(list1)
# list1.append(6)
# copy.append(7)
# print(copy)
# print(list1)


# def dis():
#     print("one")
#     yield 10
#     print("two")
#     yield 20
    
#     yield 30
# res=dis()
# print (res)
# print(next(res))
# print(next(res))
# print(next(res))
# print(next(res))



# import asyncio

# async def task1():
#     print("Task 1 started")
#     await asyncio.sleep(2)
#     print("Task 1 completed")

# async def main():
#     task = asyncio.create_task(task1())

#     print("Main function running")

#     await task

# asyncio.run(main())


# class customEception(Exception):
#     pass

# age = 15
# try:
#     if age < 18:
#         raise customEception("Age must be at least 18.")
# except customEception as e:
#     print(f"Custom Exception: {e}")

def security_guard(test):
    def check():
        print("Guard: Checking ID... OK ✅")
        test()
    return check

@security_guard
def office_work():
    print("Doing office work 💻")

office_work()

# def test(func):
#     def checking():
#         print("decorator checking")
#         # checking()
#         # office_work()
#         func()
#     return checking
# @test
# def office_work():
#     print("doing office work ")
# office_work()