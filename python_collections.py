#COLLECTIONS.....



##counter...


# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)
# print(my_counter)




# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)
# print(my_counter.items())     #using items.......




# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)
# print(my_counter.keys())     #using keys......





# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)
# print(my_counter.values())    #using values......





# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)
# print(my_counter.most_common(1))    #using most_common....





# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)      #indexing values...
# print(my_counter.most_common(9)[0][0])



# from collections import Counter
# a = "aaabbbssccddyy"
# my_counter = Counter(a)
# print(list(my_counter.elements()))    #to print in list.....







##named tuples.....


# from collections import namedtuple
# a = namedtuple("srikanth","x,y")
# c = a(1,3)
# print(c)




# from collections import namedtuple
# a = namedtuple("srikanth","x,y")
# c = a(1,3)
# print(c.x,c.y)   #to access values....





# from collections import namedtuple
# student = namedtuple("student",["name","marks","age"])
# a = student("srikanth",88,21)
# print(a.name)
# print(a.age)
# print(a.marks)






#defaultdict...


# from collections import defaultdict
# d = defaultdict(float)
# d["a"] = 1
# d["b"] = 2
# print(d["c"])





#ordered dict.....

# from collections import OrderedDict
# a = {}
# a["b"] = 2
# a["c"] = 3
# a["d"] = 4
# a["e"] = 5
# a["a"] = 1
# print(a)




#deque.....


from collections import deque
d = deque()
d.append(1)
d.append(2)
print(d)
d.appendleft(4)
print(d)
d.pop()
print(d)
d.popleft()
print(d)
d.clear()
print(d)
d.extend([1,2,3,4,5])
print(d)
d.extendleft([0,9,8,7,6])
print(d)
d.rotate(1)
print(d)
d.rotate(2)
print(d)



