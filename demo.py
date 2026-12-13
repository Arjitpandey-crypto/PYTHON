#input():input is the inbuilt function that is to take the input from the user
#by default the data will be in the fform of string


#syntax:-var_name=input('msg')
#Eg.
#sam=input("Enter:")


#to take the the integer data
#n=int(input('Enter the num:'))

#Acordding to user it will take the data
#eval():-Evaluater user input 
#data=eval(input('enter the data:'))



#output
#print:-it is the inbuilt function that is used to display the output.
#Syntax:print(val/msg,sep=' ', end= '\n')


#first program in python
print("Hello world")
print(10,20,30)
print(10,20,30,sep='#')

#sep is to steperate the no.
#single comment
#in vs code select all and press key ctrl+forwad slash t0 commrnt all linne 

print('hii' ) 
print('hello')
print('Bye')

#ignore next line and print same line

print('hii',end= ' ')
print("hello")


# i_p= eval(input('Enter the data:'))
# print(i_p)
# print(type(i_p))




#WAP to add two numbers
n1 = int(input("Enter the num1:"))
n2 = int (input("Enter the num2:"))
print( 'sum:',n1+n2)

print('sum of', n1, 'and' , n2,':', n1+n2)


print(f'sum of {n1 and {"n1+n2"}} = {n1+n2}')



#control statment :- it is uded to control the flow of exectiution of the program
#two types of control statement<<< 1st:- conditional statment <<< 2nd :- loping statment
#conditional stament are four types<<<1st:-simple if <<< 2nd:-if else <<<< 3rd:-elif<<< 4th:-nested if
#loping statment are two types<<<< 1st:-while loop<<< 2nd:-for loop



# simple if :- based on one condition we have one statment block the we are using simple if
#syntax:-
# if conditon :

# true statment block(TSB)




#WAP to print  ]the square of a numberr only if it is even.
num=int(input('Enter the number:'))
if num%2 == 0:
    print(num**2)