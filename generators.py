# def demo():
#     print("Start")
#     yield 10
#     print("Middle")
#     yield 20
#     print("End")
#     yield 30
# g = demo()
# print(next(g))  # Start → 10
# print(next(g))  # Middle → 20
# print(next(g))  # Middle → 20



# def my_gen():
#     yield 10
#     yield 20
#     yield 30
#     yield 40
# for value in my_gen():
#     print(value)




#step by step flow...
# def demo():
#     print("start")
#     yield 10
#     print("middle")
#     yield 20
#     print("end")
# g = demo()
# print(next(g))
# print(next(g))




#generator with loop...
# def n_numbers(n):
#     for i in range(1,n+1):
#         yield i
# for x in n_numbers(10):
#   print(x)




#even numbers..
# def even(n):
#     for i in range(n+1):
#         if i%2==0:
#             yield i
# for num in even(100):
#     print(num)




#square number
# def square_num(n):
#     for i in range(n+1):
#         yield i*i
# for num in square_num(10):
#     print(num)




#count vowels in string...
# def vowel_count(n):
#     count = 0
#     for i in n:
#         if i.lower() in "aeiou":
            
#             yield i
# for vowel in vowel_count("python programming"):
#     print(vowel)




#prime numbers....
# def prime(n):
#     for i in range(2,n+1):
#         for j in range(2,i):
#             if i%j==0:
#                 break
#         else:
#             yield i
# for i in prime(100):
#     print(i)




#shortcut.....
# gen = (i*i for i in range(1,6))

# for x in gen:
#     print(x)


