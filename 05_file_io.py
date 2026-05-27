# with open("first.txt","w") as f:
#     f.write("hello world")
# f.close()    

# with open("second.txt","w") as f :
#     f.write("this is my second file that i make today")
# with open("second.txt","r") as w :
#     sum =  w.read() 
#     print(len(sum))  

# with open("second.txt","r") as f:
#    data =  f.read()
#    words = data.split()
# print(len(words))      
# f.close()

# with open("third.txt","a") as f:
#     f.write("hellow world \n my name is sumit \n age 19")
# with open("third.txt","r") as f:
#    Words = f.readlines()
# print(len(Words))
# f.close()

# with open("file1.txt", "r") as f:
#     lines = f.readlines()
#     print("Lines:", len(lines))

# with open("third.txt","a") as f :
#     f.write("\n new line in the new file i mean third file ")
#     f.close()

# with open("file1.txt", "w") as f:
#     f.write("hello,\nthis is the second line of the file \n and this is thord ")
# with open("file1.txt", "r") as f:
#     data = f.read().lower()
#     count = 0
    
#     for ch in data:
#         if ch in "aeiou":
#             count += 1
    
#     print("Vowels:", count)
#     f.close()

# with open("file1.txt", "r") as f:
#     data = f.read()

# data = data.replace("oldword", "newword")

# with open("file1.txt", "w") as f:
#     f.write(data)
#     print(data)



with open("forth.txt","w") as f:
    f.write("this is my third file in python and i am not shoure to what to write in it so i am writing anythingi want,,,,abcdefghijklmnopqrstuvwxyz,abcdefghijklmnopqrstuvwxyz")

with open("forth.txt","r")as f:
    count = 0
    one = f.read().lower()
    for word in one :
        if word in "aeiou":
            count +=1
    print(f"the total number of voval is :{count}")        
    

    print(one)
    f.close()   

