print("======CALCULATOR======")
while True:
    try:
        n1=float(input("Enter first  operand :"))
        n2=float(input("Enter second operand :"))
    except ValueError:
        print("Invalid input! please enter numbers only.")
        continue
    op=input("Enter the operand(+,-,/,*)")
    if op=="+":
        result=n1+n2
        print("Result ",result)
    elif op=="-":
        result=n1-n2
        print("Result ",result)
    elif op=="/":
        if n2!=0:
            result=n1/n2
            print("Result ",result)
        else:
            print("Cannot Divisible by Zero")
            continue
    elif op=="*":
        result=n1*n2
        print("Result ",result)
    else:
        print("Invalid Operator")
        continue
    while True:
        again=input("Do you Want to Calculate again? (yes/no)").strip().lower()
        if again=="yes":
            break
        elif again=="no":
            print("Thank you")
            break
        else:
            print("Invalid! please enter 'yes' or 'no'")
    if again=="no":
        break
            
    
