# Incorrect code
# keyword Define is not use in python
# define sub(x, y)
# # Return statement is also outside of function
# return x + y


# Correct code
# Define a function sub with two parameter
# def sub(x, y):
# #     return the sum of two number
#     return x + y
# #     call function and display result
# print(sub(10, 15))


# # incorrect code
# # # define should be def
# define describe_pet(pet_name, animal_type='dog'):
#      print("\nI have a " , animal_type ,".")
#      print("My " , animal_type + "'s name is " , pet_name + ".")
# # # and rest of the code is missing
# # 
# 


# # correct code
# # define function with two parameter
# # animal_type has default value of dog
# def describe_pet(pet_name, animal_type='dog'):
# #     display animal type
#       print("\nI have a ", animal_type, ".")
# #       display animal name
#       print("My",animal_type + "'s name is", pet_name + ".")
# # calling function with pet name
# describe_pet("Tommy")




# incorrect code
# define a function to check even or odd
# def type_of_int(i):
#     
# #     inccorect condition for checking even number
#     if i // 2==0:
#         return 'even'
#     else:
#         return'odd'
# 

# correct code
# # define a function to check even or odd
# def type_of_int(i):
# #     check if remainder is zero
#     if i % 2==0:
#         return 'even'
#     else:
#         return 'odd'
# # calling the function
# print(type_of_int(68))
# 
# 


# # define the outer function
# def test(a):
# #     
# # #     define the inner function
#      def add(b):
# # #         assign positive 1 to a
#          a =+ 1
# # #         return the sum of a and b
#          return a + b
# # #     return the inner function
#      return add
# # # store the return function
# func = test(4)
# # # call function and display result
# print(func(4))
#         

# define a function
# def return_none():
# # #     return function without any value
#      return
# # # call function and display result
# print(return_none())



# define a function to check number range
# def test_range(n):
# #     check whether number is between 3 and 8
#     if n in range(3, 9):
#         
# #         dispaly this if in range
#         print(n, "is in the range")
#     else:
# #         dispaly this if number is not in range
#         print("The number is outside the given range.")
# # call function with different number
# test_range(7)
# test_range(10)
# test_range(4)


 

# # define a fuction with one paramete
# def favourite_book(title):
# #     display result
#     print("One of My Favourite Book is", title)
# # call function with book name
# favourite_book("Alice in Wonderland .")

# 


# define a function to find max number
# def max(a,b,c):
# # #     check a is equal or greater to other
#      if a>b and b>=c:
#          return a
# # #     check if b is equal or greater to other
#      elif b>a and b>=c:
#          return b
# # #     if nothing is match C is run
#      else:
#          return c
# # 
# # # call fuction and display result
# print("The max is",max(10,20,30))
# #




# # define a function to calculate GCD
# def gcd(a, b):
# #     repeat until b become zero
#     while b != 0:
# #     store remainder in a new calculation
#         a, b = b, a % b
# #         return the gcd
#     return a
# # calling  function 
# print("GCD is:", gcd(12 ,18))
#     
# 
# 

# define a function with default countery name Pakistan
def describe_city(city, country='Pakistan'):
#     display city and country name
    print(city, "is in", country)
# call function with three cities names
describe_city("Karachi")
describe_city("Lahore")
describe_city("Sialkot")










