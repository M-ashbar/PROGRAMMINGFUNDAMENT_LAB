# 
# # # # INCORRECT CODE
# prompt = "\nPlease enter the name of City you have visited:"
# prompt += "\n(Enter 'quit' when you are finished.)"
# # 
# while True:
#      city = str(input(prompt))
# # # quit should be written in "" because it is a string 
#      if city == quit:
# # #break is not necessay with a semi colon 
#          break;
#      else:
#          print("I'd love to go to ", city.title(), "!")
# 
# 



# CORRECT CODE
# DISPLAY FIRST message
# prompt = "\nPlease Ente a name of City you have visited!"
# # display second message
# prompt += "\n(Enter 'quit' when you are finished )"
# 
# # start an infinite loop
# while True:
# #     take city name from user
#     city = input(prompt)
#     
# #     check if the user entered on quit prompt
#     if city == "quit":
# #         stop the loop
#         break
# #     display city name in title case
#     else:
#         print("I'd love to go to",city.title(), "!")






# # INCORRECT CODE
# if x >2:
#     if y >2:
#         z= x+y
# # display z not y sum is stored in z
#         print("z is",y)
# #    else is missing a colon
#     else
#     print("x is", x)



# CORRECT CODE
# Assign value to variable
# x = 5
# y = 4
# # check x is greater than 2
# if x > 2:
# #     check y is greater then 2
#     if y >2:
# #         add x and y
#         z = x +y
#         #display the sum
#         print("z is ",z)
# #      run if y is greater than 2
#     else:
#         print("x is ",x)




# Incorrect code
# balance = int(input("Enter your balance:"))
# # true should be True capital T 
# while true:
# # countinue make an infinite loop if balance is 9000 or less
#     if balance <= 9000:
# # semicolon after continue is unnessecary
#         continue;
# # balance is not updated inside the loop
# balance = balance + 999.99
# print("Balance is", balance)



# # CORRECT CODE
# # take balance from user
# balance = float(input("Enter your Balance : "))
# # while balance is less or equal to 9000
# while balance <= 9000:
# # increased balance by 999.99
#     balance = balance + 999.99
# # display result   
# print("Balance is", balance)



# Initialize value
# i = 10

# # check first condition
# if i == 10:
# #     check again if i smaller than 10
#     if i < 15:        
# #display message
#         print("i is smaller than 15")
# #     check another condition
#     if i < 20:
# #     display message
#         print("i is smaller than 20 too")
# #     display if i is not smaller than 12
#     else:
# #     display result
#         print("i is greater than 15")
# 
# 

# 
# # # initialize var
# i = 1
# j = 2
# k = 3
# 
# # check first condition
# if i > j:
# #     check second condition
#     if i >k:
# #     Display A
#         print('A')
# #         Else is outside of if
# else:
# #     display B
#     print('B')
# 


# # Initialize Var
# i = 1
# j = 2
# k = 3
# 
# # check first condition
# if i > j:
# #     Check econd condition
#     if i > k:
# #     Display A
#         print('A')
# #     else is inside of if
#     else:
# #         display B
#         ('B')


# outer loop run from 0 to 4
# for i in range(0, 5):
# #     this loop run accod=rding to i
#     for j in range(i):
# #     print i on the same line
#         print(i, end=' ')
# #     move to next line
#     print()


# # initialize sum with 0 
# total = 0
# # initialize factorial with 1
# fact = 1
# # repeatation of loop for first seven terms
# for i in range(1, 8):
# #     calculate factorial 
#     fact = fact * i
# #     calculate each term of this series
#     term = i / fact
# #     add term to total sum
#     total = total + term
# # Display result 
# print("The sum of first seven terms is:", total)



# # check number from 900 to 1000
# for num in range(900,1001):
# # #     assume the number is prime
#      is_prime = True
# # #     check divisibility from 2 to num-1
#      for i in range(2, num):
# # #     check num is divisible by i
#          if num % i == 0:
# # #     number is not prime
#              is_prime = False
# # #     stop checking this number
#              break
# # #     print only prime number
#      if is_prime:
#          print(num)
# #


# outer loop generates tables from 1to 5
for i in range(1, 6):
# display heading
    print("Multliplication Table of", i)
# inner loop generate multiplicati from 1 to 10
    for j in range(1, 11):
#         calculate multiplication
        result = i * j
#     display multiplication using format
        print("{:02d} X {:02d} = {:02d}".format(i, j, result))
#         dispaly empty line between tables
    print()  











































