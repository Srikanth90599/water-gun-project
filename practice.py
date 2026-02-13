# a= input().lower()

# vowels = "aeiou"
# if a in vowels:
#     print("vowel")
# else:
#     print("consonent")



# a = int(input())
# for i in range(1,11):
#     print(f"{a} x {i} = {i*a}")

# for i in range(2,101,2):
#     print(i)

# a = int(input())
# count = 0
# for i in a:
#     i //=10
#     count+=1
# print(count)


# a = (input())
# print(len(a))

# a = int(input())
# reverse = 0
# while a!=0:
#     digit = a%10
#     reverse = reverse*10+digit
#     a//=10
# print(reverse)


# num = int(input())
# sum = 0
# while num!=0:
#     digit = num%10
#     sum+=digit
#     num//=10
# print("sum of digits:",sum)


# num = str(int(input()))
# sum =0
# for i in num:
#     sum+=int(i)
# print(sum)


# a = input().lower()
# vowels = "aeiou"
# vowel_count = 0
# conso_count = 0
# for i in a:
#     if i in vowels:
#         vowel_count+=1
#     else:
#         conso_count+=1
# print("vowels:",vowel_count)
# print("consonents",conso_count)

# a = input()
# replace =""
# for i in a:
#     if i!=" ":
#         replace+=i
# print(replace)

# a = [1,2,3,4,5,6,7,8,9,0]
# print(min(a),max(a))



# a = [1,2,3,4,5,3,2,1,7,8,9]
# b = []
# for i in a:
#     if i not in b:  ##removed duplicate values....
#         b.append(i)
# print(b)

# a = [1,1,2,3,4,3,4,5,6,7,888,954,333,22,333]
# print(list(set(a)))


# a = [1,2,3,4,5]
# rev = []
# for i in a:
#     rev=[i]+rev
# print(rev)


# a = [1,2,3,4,5]
# print(a[::-1])






# a = 12345
# reverse = 0
# while a!=0:
#     digit = a%10
#     reverse = reverse*10+digit
#     a//=10
# print(reverse)


# a = int(input())
# sum = 0
# while a!=0:
#     digit = a%10
#     sum+=digit
#     a//=10
# print(sum)


# a = "srikanth is typing"
# vowels = "aeiou"
# vowel_count=0
# conso_count=0
# for i in a:
#     if i in vowels:
#         vowel_count+=1
#     else:
#         conso_count+=1
# print("vowels",vowel_count)
# print("consonets",conso_count)

# a = input()
# b = a[::-1]
# if a==b:
#     print("palindrome")
# else:
#     print("not")

# a = input()
# remove = ""
# for i in a:
#     if i!= " ":
#         remove+=i
# print(remove)


# a = input()
# print(a.replace(" ","200%"))

# a = [1,2,3,4,55,6,6,99,0]
# print(min(a),max(a))

# a = [1,22,3,4,55,4,33,6,7,88,88,99,99,0,0,0]
# b = []
# for i in a:
#     if i not in b:
#         b.append(i)
# b.sort()
# print(b)

# a = [1,2,3,4,5]
# rev = []
# for i in a:
#     rev = [i]+rev
# print(rev)


# a = "file handling concept"
# with open("notes.txt","a") as f:
#     f.write(a)

# with open("sri.txt") as f:
#    lines= f.readlines()
# print("total line:",len(lines))


# a = 10
# b = 5
# def add (a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# print(add(10,5))
# print(sub(10,10))


# from collections import Counter

# a = [1,2,2,2,3,4,5,5,5,6,7]
# count = Counter(a)
# print(count.most_common(3)[1][0])



from collections import namedtuple
# student = namedtuple("student",["name","marks","age"])
# a = student("srikanth",88,21)
# print(a.name)
# print(a.age)
# print(a.marks)



# s = "hello"
# ans = 0
# for i in range(len(s)):
#     a = ord(s[i])
#     b = ord(s[i+1])
#     temp = abs(a-b)
#     ans += temp
# print(ans)



# s = "hello"
# ans = 0
# for i in range(len(s)-1):

#    ans += abs(ord(s[i]) - ord(s[i+1]))
# print(ans)





# l = ["--X","X++","++X"]
# x = 0
# for i in range (len(l)):
#    temp = l[i]
#    if temp=="--X" or temp=="X--":
#       x = x-1
#    if temp=="++X" or temp =="X++":
#       x = x+1
# print(x)





# a = "1.1.1.1"
# result = ""
# for i in a:
#     if i==".":
#         result+="[.]"
#     else:
#         result+=i
# print(result)




# a = "aA"
# b = "aAAbbbb"
# count=0
# for i in b:
#     if i in a:
#         count+=1
# print(count)


#double for loop...
stones = "abbBBB"
jewels = "ab"
ans = 0
for i in jewels:
    for j in stones:
        if i==j:
            ans +=1
print(ans)