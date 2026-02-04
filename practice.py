#
# adding the numbers 
# a=312
# b=0
# for i in range(len(str(a))):
#     c=a%10
#     b+=int(c)
#     a=a//10
# print(b)


# reversing the number
# b=0
# for i in range(len(str(a))):
#     c=a%10
#     b=b*10+c
#     a=a//10
# print(b)


# distance between two points
# logic sqrt((x2-x1)**2+(y2-y1)**2)
# import math 

# x1=3
# y1=4
# x2=4
# y2=3
# dist=((x2-x1)**2+(y2-y1)**2)
# print(math.sqrt(dist))


# valid triangle
# logic a+b>c, b+c>a, c+a>b ->true else false


# a=7
# b=10
# c=5
# if ((a+b)>c) and ((b+c)>a) and ((c+a)>b):
#     print("we can build the valid triangle")
# else:
#     print("we can't build the perfect triangle")

# factorial of the number

# a=int(input("enter the number that you want to know the factorial of: "))
# b=1
# for i in range(1,a+1):
#     b*=i
# print(b)


# pair cubic count
# ex 1**3+2**3=9 ->true return 2 
n=9
count=0
for i in range(1,n+1):
    for j in range(n+1):
        if i**3 + j**3==n:
            count+=1
print(count)