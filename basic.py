'''print(10)
print(20)
a = 25
b = 30
c = a + b
print(c)'''

''' Loop '''
'''while''

''-----syntax---
 initialization
 while condition:
     body
     increment/decrement'''


'''i = 1   
while i < 10:
    print(i)
    i += 1'''

# WAP to print 1 to N .(N = user )

'''n = int(input("Enter any number"))
i = 1

while i <=n :
    print(i)
    i+=1 '''



'''# WAP to print 10 to 1 .

''i = 10
while i >= 1:
    print(i)
    i-=1 '''




'''for loop '''

'''syntax'''
'''for i in iterator/collection/range()
   print(body)'''






'''for i in "kumar":
    print(i)'''

'''range()'''

'''syntax--
range([start],end,[step])
start is optional
end is mendetory
step is optional '''


'''for i in range(10):
    print(i)'''

'''for i in range(0,20,2):
    print(i)'''

'''for i in range(10,1,-1):
    print(i)'''

'''for i in range(10):
    print("I am sorry")'''


'''# WAP to print 5 table .using while
  5 * 1 = 5'''

'''i = 1
mun = 5*i

while i <=10:
    print("5*",i,"=",mun)
    i+=1'''


'''i = 1
while i <=10:

    print("5 *",i ,"=", 5 * i )
    i += 1'''

# control statement
'''1 break - to terminate the current block
pass - it is a placeholder used for just symtatical code complietion'''

''' 3 continue - to skip the current iteration'''


'''i = 1
while i<=10:
    if i == 5:
        break
    
    print(i)
    i+=1'''


# continue

'''i = 1
while i <= 10:
    if i == 5:
        continue
    print(i)
    i+=1'''

'''for i in range(1,11):
    if i==5:
        continue
    print(i)
    i+=1'''

# pass

'''for i in range(1,11):
    if i==5:
        pass
    print(i)'''


# nested loop - a loop inside another loop

# WAP to print multiplication table of given range
'''n1 = int(input("enter number : "))
for i in range(1,11):
    print(n1,"*",i,"=",n1*i)'''
'''n1 = int(input("Enter 1st numberm : "))
n2 = int(input("enter 2nd number : "))

for n in range(n1,n2+1):
    for i in range(1,11):
        print(n,"*",i,"=",n*i)''''

# square pattern
'''12345'''
'''12345'''
'''12345'''
'''12345'''
'''12345'''

''''for i in range(1,6):
    for j in range(1,6):
        print(j,end= " ")
    print()'''


# right half pyramid/right angle triangle



'''for i in range(1,6):
    for j in range(1,i+1):
        print(j,end= " ")
    print()'''


for i in range(1,6):
    for j in range(1,i+1,-1):
        print(j,end=" ")
    print()


