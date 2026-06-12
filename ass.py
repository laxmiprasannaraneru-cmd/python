height=int(input("enter the height"))
def pyramid(height):
    res=""
    for i in range(1,height+1):
        res+="*"*i+"\n"
    return res    
    
print(pyramid(height))


word=input("enter the word")
pattern=input("enter the pattern")

print(word.count(pattern))



for i in range(1,5+1):
    for j in range(1,5+1):
        if(i+j) % 2== 0:
            print("X", end=" ")
        else:
            print("O", end=" ")
    print()