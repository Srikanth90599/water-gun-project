#MAP()  FILTER()   REDUCE()


#MAP()....


def cube(x):
    return x*x*x
print(cube(3)) 
l = [1,2,4,6,4,3]
# new = []
# for i in l:
#     new.append(cube(i))
new = list(map(cube,l))
print(new)
