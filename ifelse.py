#if else:-based on condition we have two diffrent statements 
#1.true statment block 
#2.false statement block

#1.mutable or not 
data = eval(input("enter the number:"))
if type(data) in [list,set,dict]:
    print(data,"mutable data")
else:
    print(data,"immutable data ")
    
    
