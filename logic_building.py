#sum of numbers....
# a,b = map(int,(input().split(",")))
# print(a+b)


#difference of numbers....
# a,b = map(int,(input().split(",")))
# print(a-b)


#product of numbers...
# a,b = map(int,(input().split(",")))
# print(a*b)



#quotient of number...
# a,b = map(int,(input().split(",")))
# print(a/b)



#remainder of number....
# a,b = map(int,(input().split(",")))
# print(a%b)



#swap two numbers...
#a,b = input().split(",")
# a,b = b,a
# print(a,b)


#even or odd...
# a = int(input())
# if a%2==0:
#     print("even")
# else:
#     print("odd")



#positive,negative,zero
# num = int(input())
# if num>0:
#     print("positive")
# elif num<0:
#     print("negative")
# else:
#     print("zero")



#largest of three numbers...
# x,y,z = map(int,input().split(","))
# if x>y and x>z:
#     print(f"{x} is greater")
# elif y>x and y>z:
#     print(f"{y} is greater")
# else:
#     print(f"{z} is greater")



#check number is divisible or not...
# num = int(input())
# if num %5==0:
#     print("divisible")
# else:
#     print("not")


#celsius to fah....
# cel = int(input())
# print(cel*(9/5)+32)


#fahrenheit to celsius
# fah = float(input())
# print((fah-32)*(5/9))



#area of ractangle....
# l,b = map(float,input().split(","))
# area =l*b
# print(area)




#area of circle...
# rad = int(input())
# area = 3.141*rad*rad
# print(area)




#perimeter of square...
# side = int(input())
# perimeter = 4*side
# print(perimeter)




#simple interest..
# price = int(input("price:"))
# rate_of_interest = int(input("interest:"))
# time = int(input("time:"))
# simple_interest = (price*rate_of_interest*time)/100
# print(simple_interest)



#compound interest...
# p = int(input("price:"))
# r = int(input("rate:"))
# t = int(input("time:"))
# compound_interest = p*(1+r/100)**t-p
# print("compound interest: ",compound_interest)




#leap year....
a = int(input())
if (a%4==0 and a%100!=0) or a%400==0:
    print(a,"leap year")
else:
    print(a,"not leap year")




#check vowwl or consonent...
# a = input("enter a character: ").lower()
# if a in "aeiou":
#     print("vowel")
# else:
#     print("consonent")




#ASCII value of character....
# a = input("enter the character:")
# print(ord(a))




# #square of a number...
# a = int(input())
# print("square is:",a*a)




#cube of number....
# a = int(input())
# print("cube:",a**3)




#square root of number...
# import math
# num = int(input())
# print("square root",math.sqrt(num))




#sum of n natural numbers....
# n = int(input("Enter N: "))
# sum_n = n * (n + 1) // 2
# print("Sum:", sum_n)




# sum of n even numbers...
# n = int(input())
# b = n*(n+1)
# print(b)




#factorial of number...
# n = int(input())
# fact = 1
# for i in range(1,n+1):
#     fact = fact*i
# print(fact)



#multiplication table...
# n = int(input())
# for i in range(1,11):
#     print(n,"x",i ,"=",n*i)





#reverse a number...
# i = int(input())
# rev = 0
# while i!=0:
#     digit = i%10
#     rev = rev *10+digit
#     i = i//10
# print(rev)
#...................................
# num = int(input())
# print(str(num)[::-1])





#sum of digits of a number....
# num = str(input())
# sum = 0
# for i in num:
#     sum+=int(i)
# print(sum)
#...........................
# num = int(input())
# sum = 0
# while num!=0:
#     digit = num%10
#     sum+=digit
#     num = num//10
# print(sum)






#palindrome number....
# num = input()
# b = num[::-1]
# if b==num:
#     print("palindrome")
# else:
#     print("not")
#..........................
# num = int(input())
# rev = 0
# temp = num
# while num!=0:
#     digit = num%10
#     rev = rev*10+digit
#     num = num//10
# if temp==rev:
#     print("palindrome")
# else:
#     print("not palindrome")





#prime number ot not....
# num = int(input())
# if num<=1:
#     print("not prime")
# else:
#     for i in range (2,num):
#         if num%i==0:
#             print("not prime")
#             break
#     else:
#         print("prime")





#print prime numbers from 1 to n...
# num = int(input())
# for i in range(2,num+1):
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         print(i)




#GCD(greatest common divisor.)
# a = int(input())
# b = int(input())
# while b!=0:
#     a,b =b,a%b
# print("GCD:",a)




#LCM(Least commoon multiple)
# a = int(input())
# b = int(input())
# x,y = a,b
# while y!=0:
#     x,y = y,x%y
# gcd = x
# lcm = a*b//gcd
# print(lcm)



