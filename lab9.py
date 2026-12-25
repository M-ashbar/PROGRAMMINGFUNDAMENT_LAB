# Incorrect code
# check apple is the list
# syntax is wrong and result is not display
# 'apple' is in ['orange','apple','grape']


# correct code
# creating a list of fruits
# fruits = ['orange','apple','grape']
# # check apple is exist in list
# result = 'apple' in fruits
# # display the result
# print(result)



# incorrect code
# define function to count element
# def countx(lst, x):
# #     return number of occurrences of x
#     return lst.count(x)
# 
# # function is not called so result is not display
# 

# correct code
# define function to count element
# def countx(lst,x):
# # count to check how many time x appear in list    
#     return lst.count(x)
# # creating a list
# numbers = [1,2,3,2,4,2,5]
# # calling the function
# result = countx(numbers,2)
# # display the result
# print('count of 2 :',result)


# Ceate a list of string
# strs = ['aa','BB','zz','CC']
# # sort a list in ascending order
# print(sorted(strs))
# # sort a list in desending order
# print(sorted(strs, reverse=True))
# 

# creatv a list of numbers
# test_list = [1,4,5,8,10]
# # display orignal list
# print("Orignal list:", test_list)
# # check whether list is sorted
# if test_list == sorted(test_list):
# # display this if list is soreted    
#     print("Yes, List is sorted")
# #     
# else:
# # dispaly this if list is not soreted
#     print("No, List is not sorted")
# 


# define a function for linear search
# def linear_search(my_list, element):
# # loop through the list using index no   
#     for i in range(len(my_list)):
# #  check current element match or not       
#         if my_list[i] == element:
# # return position of element            
#             return i
# # return message if element not found        
#     return "not found"
# # create a list of number
# numbers = [10,20,30,40,50]
# # taking input from user
# search_element = int(input("Enter number to search: "))
# # calling the linear search function
# result = linear_search(numbers, search_element)
# # dispalying the result
# if result == "not found":
#     print("Element not found in the list")
#     
# else:
#     print("Element found at index: ",result)
# # 
# 



# define function to check common member
# def common_member(list1, list2):
# # check each element of first line
#     for x in list1:
# #  check each element of second line       
#         for y in list2:
# #   compare both element          
#             if x == y:
# #    return true if a common element is found             
#                 return True
# #    return false if no common element is found 
#     return False
# # create list1 and list2 of number
# list1 = [1,2,3,4]
# list2 = [5,6,3,8]
# # calling function with first dataset
# print("First Dataset:", common_member(list1, list2))
# 
# # create list3 and list4 of number
# list3 = [10,20,30]
# list4 = [40,50,60]
# # calling function with second dataset
# print("Second Dataset:", common_member(list3, list4))
            
            

# import random module
import random
# define function to merge two sorted list
def merge_lists(list1 ,list2):
#  creating empty list for merged elements   
    merged = []
# initialize index for both lists    
    i= 0
    j= 0
#  compare elements of both lists   
    while i < len(list1) and j < len(list2):
#      check which element is smaller   
        if list1[i] < list2[j]:
#       add smaller element to merge list      
            merged.append(list1[i])
#     move to the next element of first list
            i += 1           
        else:
#      add smaller element to merge list       
            merged.append(list2[j])
#     move to the next element of second list
            j += 1
            
#  add remaining element of first list           
    while i < len(list1):
        merged.append(list1[i])
        i += 1
# add remaining element of second list
    while j < len(list2):
        merged.append(list2[j])
        j += 1
#     returning the final merge list    
    return merged
# generate first list with random no
list1 = [random.randint(1, 50) for i in range(5)]
# generate second list with random no
list2 = [random.randint(1, 50) for i in range(5)] 
# sorting both list in ascending order
list1 = sorted(list1)
list2 = sorted(list2)
# display both lists
print("First Sorted List:", list1)
print("Second Sorted List:", list2)
# calling the merge function
result = merge_lists(list1, list2)
# display merge list
print("Merged Sorted List:", result)





