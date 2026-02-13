#creating a iterator...
# a = [1,2,3,4,5]
# iterator = a.__iter__()
# print(type(iterator))
# print((iterator.__next__()))
# print((iterator.__next__()))
# print((iterator.__next__()))
# print((iterator.__next__()))
# print(next(iterator))



class MyIterator:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num <= 5:
            val = self.num
            self.num += 1
            return val
        else:
            raise StopIteration
obj = MyIterator()

for i in obj:
    print(i)
