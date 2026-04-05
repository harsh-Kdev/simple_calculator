while True:
    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Quit")
    choice=int(input("choose an operator:"))
    result=0
    if choice == 1:
        num1=float(input("enter first number:"))
        num2=float(input("enter second number:"))
        result=num1+num2
    elif choice==2:
        num1=float(input("enter first number:"))
        num2=float(input("enter second number:"))
        result=num1-num2
    elif choice==3:
        num1=float(input("enter first number:"))
        num2=float(input("enter second number:"))  
        result=num1*num2
    elif choice==4:
     num1=float(input("enter first number:"))     
     num2=float(input("enter second number:")) 
     if num2==0:
        print("error: division by zero is not allowed") 
     else:
        result=num1/num2
    else:   
         break
    print("result:", result)


    


    