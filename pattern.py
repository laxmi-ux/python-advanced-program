'''

Print the following pattern:-

a)                   
1
22
333
4444
55555

b)
*****
****
***
**
*

'''
'''

#a)

for num in range(1,6):
    for i in range(num):
        print(num, end=" ")
    print("\n")    

    '''

#b)

for i in range(6,0,-1):
    for j in range(0,i-1):
        print("*",end=" ")
    print(" ")    