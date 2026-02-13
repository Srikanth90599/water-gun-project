#DSA ARRAYS CHAPTER.....


#indexing an array....
# arr = [0,1,2,3,4,5,6,7,99,9]
# print(arr[8],arr[3])
# print(arr[4],arr[0])




# array methods......
# arr = [11,22,32,432,567,88,99,65]
# arr.append(123)
# arr.insert(1,100)
# arr.pop(0)
# arr.remove(99)
# arr.sort()
# arr.reverse()
# print(arr)
# print(len(arr))





#traversing an array.....

# arr = [10,20,30,40,50]
# for i in range(len(arr)):   #using for loop
#     print(arr[i])



# arr = [10,20,30,40,50]
# for i in arr:    #simple way
#     print(i)



# arr = [10,20,30,40,50]
# i = 0
# while i<len(arr):      #using while loop
#     print(arr[i])
#     i+=1




# arr = [10,20,30,40,50]
# for i in range(len(arr)):     with index and value..
#     print("index:",i,"value:",arr[i])



# arr = [1,2,3,4,5]
# sum = 0
# for i in arr:    #sum of elements..
#     sum+=i
# print(sum)



# arr = [1,2,3,4,5,6]
# for i in range(len(arr)):
#     if arr[i]%2 ==0:      #even or odd..
#         print(arr[i])




# arr = [100,400,1,2,3,4,5,6,7,8,9]
# arr.sort()
# print(max(arr))




# arr = [10,20,30,40,50]
# key = 30
# found = False
# for i in arr:
#     if i==key:
#         found = True     # check element is there or not
# if found:
#     print("element found")
# else:
#     print("not found")


#enumerate() function.....
# arr =[10,20,30,40,50]
# for i ,value in enumerate(arr):
#     print(i,value)


# arr = [10,20,30,40,55]
# for i,value in enumerate(arr):
#     if i%2 == 0:
#         print(i,value)







#prefix sum....
# arr = [1,2,3,4,5]
# ps = [0]*len(arr)
# ps[0] = arr[0]
# for i in range(1,len(arr)):
#     ps[i] = ps[i-1] + arr[i]
# print(ps)



arr = [1, 2, 3, 4, 5]

prefix = [0] * len(arr)
prefix[0] = arr[0]

for i in range(1, len(arr)):
    prefix[i] = prefix[i-1] + arr[i]

# range sum from index 1 to 3
l = 1
r = 3

if l == 0:
    result = prefix[r]
else:
    result = prefix[r] - prefix[l-1]

print(result)

