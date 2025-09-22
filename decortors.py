'''
def enrolled(studentname):         #3                #decotator function
    def enroll():#5
        print("Yes this student has been enrolled") #6
        studentname("laxmi")#7
    return enroll #4

@enrolled      #2                         #decorator name
def student(name):  #8                             
    print("Student name is", name) #9


student()    #1



#according to number I have tell how the program is executed.


'''
def orders(handlerequest):#4
    def takeorder():#6
        print("order is saved in database..")#7
        handlerequest(1005)#8
        print("Order is palced over here..")#11
    return takeorder #5


@orders#3
def handlerequest(id):#2  ,  #9
    if id==1005:#10
        print("success")
    else:
        print("order failed")
              

handlerequest()#1



#according to number I have tell how the program is executed.

