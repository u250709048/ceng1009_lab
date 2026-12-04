# def combine_list(list1,list2):
#     combine=list1+list2
#     print(combine)
#
# list1=[1,2,3,4]
# list2=["red","green","blue"]
# combine_list(list1,list2)
#
#
#
# def find_element(lista,listb):
#     for i in lista:
#         if i in listb:
#             print(i)
#
# lista=[1,2,3,4,5]
# listb=[3,4,5,6,7]
# find_element(lista,listb)







# def check_palindrome(lst):
#     palindrome=[]
#     for number in lst:
#         if number==number[::-1]:
#             palindrome.append(number)
#     return palindrome
#
#
# def second_largest(lst):
#     largest = max(lst)
#     second=None
#     for number in lst:
#         if number != largest:
#             if second is None or number > second:
#                 second = number
#         return second


# def filter_range(lst):
#     list=[]
#     for number in lst:
#         if number>=10 or number<=100:
#             list.append(number)
#         return list




# def interleave_strings(s1,s2):
#     result =""
#     for i in range (len(s1)):
#         result+=s1[i]+s2[i]
#     return result


# def factorial(n):
#     factorial = 1
#     for i in range(1,n+1):
#         factorial *= i
#     return factorial
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total=total+factorial(int(digit))
#     return total==n




# passed=0
# failed=0
# total=0
# count=0
#
# score=int(input("enter score"))
# while score!=-1:
#     if score>=60:
#         passed+=1
#     else:
#         failed+=1
#     total+=score
#     count+=1
#     score=int(input("enter score"))



# def modify(x, numbers):
#     x+= 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)

