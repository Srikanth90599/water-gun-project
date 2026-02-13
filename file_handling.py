
# f = open("sample.txt")
# b = f.read()
# print(b)      ##read a file.....
# f.close()


# a = "what is thus"
# f = open("sri.txt","w")
# f.write(a)     ##write a new file....
# f.close()


##using readline() function....


# f = open("sri.txt")
# line = f.readlines()   ##convert to single line like list...
# print(line)
# f.close()


# f= open("sri.txt")
# line = f.readline()
# while(line!=""):       ##using loop....
#     print(line)
#     line = f.readline()
# f.close()


# a = "gambare gambare"
# f = open("sri.txt","a")   ## using append mode...
# f.write(a)
# f.close()


##with statement....

# with open("sri.txt") as f:  #read file...
#     print(f.read())

#u dont need to close it automatically it closes...
   



# a = "what the wakanda"
# with open("sample.txt","w") as f:   ##write a file...
#     f.write(a)



# practice set....


# f = open("sample.txt")
# a = f.read()
# if "wakanda" in a:
#     print("present")   # given word prsent or not
# else:
#     print("not present")
# f.close()



# with open("sri.txt") as f:
#    lines= f.readlines()       ##length of lines....
# print("total line:",len(lines))



# with open("notes.txt") as f:
#     line =f.read()
#     words = line.split()     #no of words in file...
#     print("total words",len(words))




# with open("notes.txt") as f:
#   file=  f.read()
# if "srikanth" in file:  ##word in file orr not....
#   print('found')
# else:
#   print("not found")




# with open("notes.txt") as f:
#     file = f.read()      ##print upper case....
#     print(file.upper())   



# import random

# def game():
#     print("your playing the game....")
#     score = random.randint(1,50)
#     with open("hiscore.txt") as f:
#         hiscore = f.read()
#         if hiscore!="":
#             hiscore = int(hiscore)
#         else:
#             hiscore = 0
#     print(f"your score:{score}")
#     if(score>hiscore):
#         with open("hiscore.txt","w") as f:
#             f.write(str(score))
#     return score
# game()




#file of words count cheyyadam...
# with open("sample.txt") as f:
#     b = f.read()
#     words = b.split()
#     print("total words:",len(words))




#file lo enni lines vunnai...
# with open("sri.txt") as file:
#     line = file.readlines()
#     print("total line:",len(line))



#specific word count cheyydam....
# with open("sample.txt") as file:
#     words = file.read().lower()
#     print("total count:",words.count("hello"))




#copy one file content to another file.....
# with open("sample.txt") as f:
#     with open("sri.txt",'w') as a:
#         a.write(f.read())



#to find longest word in the file....
with open("sample.txt", "r") as file:
    words = file.read().split()
    longest = max(words, key=len)
    print("Longest word:", longest)
