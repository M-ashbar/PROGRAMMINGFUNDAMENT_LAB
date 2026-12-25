# Incorrect code
# def must be lowercase
# Def max_list(list):
# # avoid "list" as a variable
#     max=list[0]
# # wrong syntax for "for loop" 
#     for is in list:
# # elif cannot be uesd without previous if
#         elif a > max:
# # update maximum value   
#             max = a
# # return value outside the loop          
#     return max
# 
# # call function with parenthesis not square bracket
# print(max_list[1,2,-8,0])

 

# Correct code

# define a function to find maximum number
# def max_list(numbers):
# # assume first element is maximum 
#     maximum = numbers[0]
# # check every element in list  
#     for a in numbers:
# # compare a with maximun     
#         if a > maximum:
# #     update maximum value       
#             maximum = a
# # return largest number
#     return maximum
# # call function and dispaly the result
# print(max_list([1,2,-8,0]))



# Incorrect code
# cesate a set of motorcycles brand
# motorcycles = {'Honda','Yamaha','Suzuki'}
# 
# # dispaly bike names
# print(motorcycles)
# 
# # set do not support indexing
# del motorcycles(0)
# 
# # display updated value
# print(motorcycles)



# correct code

# create a set of motorcycles brands
# motorcycles = {'Honda','Yamaha','Suzuki'}
# 
# # display bike names
# print(motorcycles)
# 
# # remove honda from the set
# motorcycles.remove('Honda')
# 
# # dispaly updated result
# print(motorcycles)




# incorrect code
# Def must be lowercase
# Def dupe_V1(x):
# # create empty list  
#     y = []
# #  check every element in list   
#     for i in x:
# # check if emelent is not already present 
#         if i not in y:
# #     incoorect append syntax
#             y(append(i))
#             
# #     return is inside the loop
# # it should be outside the loop
#             return y
#         
# # create list with duplicate number
# a = [1,2,3,4,3,2,1]
# 
# # python require parenthesis with print
# print a
# 
# # function call must be parenthesis
# print dupe_V1(a)
#             
            
            

# correct code
# define func to remove duplicate number
# def dupe_V1(x):
# # create an empty list   
#     y = []
# # check every element in list 
#     for i in x:
# #     check if element is not already present  
#         if i not in y:
# #     add element to new list    
#             y.append(i)
# #    return the list without duplicate       
#     return y
# # create list contain duplicate
# a = [1,2,3,4,3,2,1]
# 
# # dispaly orignal list
# print(a)
# # Display list after removeing dulpicate
# print(dupe_V1(a))
#             
            
            
            
            
# create list1           
# list1 = [1,2,4,5,6,7,8]
# # display select element from index -4to-1
# print("Negative Slicing:", list1[-4:-1])
# 
# # create second list
# x = [1,2,3,4,5,6,7,8,9]
# # display every second element starting from index 0
# print("Odd Number:", x[::2])
#             



# def a function to multiply list element
# def multiply_list(elements):
# # initialize multiplication result  
#     t = 1
# #   check every element in list  
#     for x in elements:
# #     multiply current element with t  
#         t *= x
# # return final result  
#     return t
# # call function and display result
# print(multiply_list([1,2,9]))



# def a function with default empty list
# def add(x, lst=[]):
# #  check if x is not already present   
#     if x not in lst:
# #     add x to the list   
#         lst.append(x)
# # return upated list    
#     return lst
# # define main function
# def main():
# # add 2 to default list  
#     list1 = add(2)
# # dispaly first line 
#     print(list1)
# # add 3 to given list
#     list2 = add(3, [11,12,13,14])
# # display second result
#     print(list2)
# # execute main function
# main()
# # 



# create list containing friends name
# names = ["Ali","Bilal","Ahmed","Amir"]
# # access each names using for loop
# for name in names:
# # dispaly friends name
#     print(name)



# display heading
# print("Old Invitee")
# # create a list of four dinner guests
# guests = ["Ali","Bilal","Ahmed","Amir"]
# # send invitations to all guests apply for loop
# for name in guests:
# #     display invite message
#     print("Dear " + name + " You are Invited for Dinner")
# # display guest who annot attend
# print("\nBilal cannot attend dinner")
# 
# # delete bilal from index 1
# del guests[1]
# 
# # using insert add naseen on same index
# guests.insert(1, "Naseem")
# # display heading
# print("\nNew Invite")
# # send updated invitation
# for name in guests:
# #    display invite message 
#     print("Dear " + name + " You are invited for dinner")
# 




# dispaly heading
# print("Append(40)")
# # create orignal list
# numbers = [30,1,2,1,0]
# # add 40 at the end of list
# numbers.append(40)
# # dispaly updated list
# print(numbers)
# 
# 
# # dispaly heading
# print("\nRemove(1)")
# # create orignal list
# numbers = [30,1,2,1,0]
# # remove the first index element
# numbers.remove(1)
# # dispaly updated list
# print(numbers)
# 
# 
# # dispaly heading
# print("\nPop(1)")
# # create orignal list
# numbers = [30,1,2,1,0]
# # remove the element at index 1
# numbers.pop(1)
# # display updated list
# print(numbers)

# 
# # # dispaly heading
# print("\npop()")
# # create orignal list
# numbers = [30,1,2,1,0]
# # remove the last element 
# numbers.pop()
# # disaply updated list 
# print(numbers)
# 
# 
# 
# # dispaly heading
# print("\nSort()")
# # create orignal list
# numbers = [30,1,2,1,0]
# # arrange element in ascending order
# numbers.sort()
# # dispaly the sorted list
# print(numbers)
#            
#             
# 
# # dispaly heading
# print("\nReverse()")
# # create orignal list
# numbers = [30,1,2,1,0]
# # reverse order of element
# numbers.reverse()
# # dispaly reverse list
# print(numbers)







# def function with no parameter
def printsquare():
# create empty list to store square    
    squares = []
# repeat loop seven times   
    for i in range(7):
# take an integar from user       
        num = int(input("Enter an integar: "))
# calculate square of number      
        square = num ** 2
#   store square in the list       
        squares.append(square)
# disaplay all square value
    print("square values:", squares)

# call function
printsquare()
















