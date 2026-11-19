rowsize=int(input("Enter the number of rows"))
half=(rowsize+1)//2
for i in range(1,half+1):
    for j in range(half-i):
        print(" ",end="")
    num=1
    for j in range (2*i-1):
        print(num,end="")
        num+=1
    print()