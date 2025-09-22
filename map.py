'''
numbers=[1,2,3,4,5]
res=tuple(map((lambda x:x**2),numbers))   # we can convert map into list, tuple, sets
print(res)
'''

def squares(a):
    return a*a

def cube(a):
    return a*a*a

def four(a):
    return a*a*a*a

functions=[squares,cube,four]
numbers=[2,3,4,5,6]

for i in numbers:
    res=list(map((lambda x:x(i)),functions))
    print(res)


  '''
    note: 
          i=2
          res=list(map((lambda x:x(i)),functions))
              list(map((lambda x:x(i)),[squares,cube,four]))
                                x: square(i),cube(i),four(i)
                                x:square(2),cube(2),four(2)
                                [4,8,16]

                                x: square(3),cube(3),four(3)
                                [9,27,81]
