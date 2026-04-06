
# Calculator V0.2

from math import *
from Conversion_Calc import *
from Physics_get import *
def add(x,y):
   return(x+y)
def sub(x,y):
    return(x-y)
def mult(x,y):
 return(x*y)
def div(x,y):
    return(x/y)
    

Want_to_leave = False
while Want_to_leave == False :
    # -- START OF NORMAL CALCULATOR--
    User_choice = input("Choose: 1: addition 2: substraction,  3: multiplication, 4 : division, 5 : squareroot, L : to leave, C for conversion, 6 P for physics : ")
    if User_choice == '1':
        num1 = float(input("Pick the first number : "))
        num2 = float(input("Pick the second number : "))
        answer =  add(num1,num2)
        print(f"This makes : {answer}")

    elif User_choice == '2':
        num1 = float(input("Pick the first number : "))
        num2 = float(input("Pick the second number : "))
        answer = sub(num1,num2)
        print(f"This makes : {answer}")

    elif User_choice == '3':
        num1 = float(input("Pick the first number : "))
        num2 = float(input("Pick the second number : "))
        answer =  mult(num1,num2)
        print(f"This makes : {answer}")
    
    elif User_choice== '4':
        num1 = float(input("Pick the first number : "))
        num2 = float(input("Pick the second number : "))
        if float(num2)== 0 :
            print(" ERROR! Cant divide by 0.")
        else :
            answer = div(num1,num2)
            print(f"This makes : {answer}")
    elif User_choice == '5':
        num1 =float(input("Pick the number you want find the squareroot : "))
        print(f"this equals to {sqrt(num1)}") 
        
    elif User_choice == 'L'or User_choice == 'l':
        print("Good Bye!")
        Want_to_leave = True
        #-- END OF NORMAL CALCULATOR--

        # -- START OF CONVERSION --
    elif User_choice == "c":
        conversion_picker = input("Pick one for meters into feets, 2 for feets for into meters, 3 for lb-->kg, 4 for Lb to kg :")
        if conversion_picker == "1":
            User_choice = input("Pick the number: ").lower()
            answer = mt_ft(User_choice)
            print(f"This makes {answer} Ft.")

        elif conversion_picker =="2":
            User_choice= input("Pick the number: ")
            answer = ft_mt(User_choice)
            print(f"This makes {answer} Mt")

        elif conversion_picker =="3":
            User_choice = input("Pick the number: ")
            answer = kg_lb(User_choice)
            print(f"This makes {answer} lb.")

        elif conversion_picker =="4":
            User_choice = input("Pick the number: ")
            answer = lb_kg(User_choice)
            print(f"This makes {answer} kg.")
            # -- END OF CONVERSION--
            # --Start of PHYSICS!--
    elif User_choice == "P".lower():
        User_choice.lower()
        User_choice = str(input("Choose between getting the weight(W),mass(m), intensity(g)"))
        if User_choice == "W":
            Mass_value = input("What's the mass?")
            intensity_value = input("What's the value of the intensity?")
            ans = Weight(Mass_value,intensity_value)
            print(f"This makes {ans} N")

    else:
        print("No, pick 1,2,3,4, L or C(c).")  