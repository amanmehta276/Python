# import sys


# def sum_even_numbers(numbers):
#     return sum(number for number in numbers if number % 2 == 0)


# values = list(map(int, sys.stdin.buffer.read().split()))
# n = values[0]
# numbers = values[1:1 + n]

# print(sum_even_numbers(numbers))

# inputs in python--------------------
# ------------------1-------------------
# n=int(input("Enter any amout of digits : "))
# a=list(map(int, n.split()))
# print(a)


# ----------------2-------------------
# a=list(map(int,input().split()))
# print(a)



# -----------------3-------------------
# arr=input().split()
# print(arr)


# -----------------4-------------------
# a=list(input())
# print(a)


# -----------------5-------------------
# data={}

# for _ in range(3):
#     key,value=input().split()
#     data[key]=value

# print(data)

# ------------------6-------------------
# import json

# data = json.loads(input())
# print(data.get("name", "Name not found"))


# -----------------7-------------------
# from collections import Counter, counter
# arr=list(map(int,input().split()))
# freq=Counter(arr)




# ------------------8-------------------
# n,m=map(int,input().split())

# matrix=[]

# for _ in range(n):
#     row=list(map(int,input().split()))
#     matrix.append(row)

# print(matrix)




# -----------------9-------------------
# n=int(input())
# pairs=[]

# for _ in range(n):
#     a,b=map(int,input().split())
#     pairs.append((a,b))

# print(pairs)


# reverse the words in a string-------------------
# mehta
# a=input("Enter the word : ").split()
# print(" ".join(a[::-1]))


# sum of digits in a number-------------------
a=int(input("Enter the number: "))
t=0
while a>0:
    t+=a%10
    a//=10
print(t)