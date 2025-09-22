class Calculator:
    def add(self,*args):
        result=0
        for n in args:
            result+=n
        
        return result

obj1=Calculator()

result=obj1.add(1)
print(result)
result=obj1.add(1,2)
print(result)
result=obj1.add(1,2,3)
print(result)
result=obj1.add(1,2,3,4,5,6,7,8,9,10)
print(result)