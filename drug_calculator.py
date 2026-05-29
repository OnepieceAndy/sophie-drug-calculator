# Drug calculator

import math

def only_number(prompt):
    """ Remind and Ask users only enter numbers into this calculator, Prevent calculator crashes completely"""
    while True:
        user_input = input(prompt)
        
        try:
            # analyse user's input and turning the input to float in order to catch "abc" error
            number = float(user_input)

            
            # catch the correct number

            if number > 0 and math.isfinite(number):
            
                return number
        

            else: # hand the rest number
                print("Warning! A medication number should above 0 and less infinity. \n")
                continue
                
        

        except ValueError:
            # prevent an invalid input
            print("Reminder: only NUMBERS(digits) are accepted.\n")
          

    

def calculate_volume_required(strength_required, stock_strength, volume_of_stock):
    """ calculate the volume needed using a stock medication.

    Formula: volume_required = (strength_required/stock_strength) * (volume_of_stock/1)
    All units must match before calling this function.
    """
    return (strength_required/stock_strength) * (volume_of_stock/1)

def calculate_tablet_required(strength_required, stock_tablet_strength):
    """ calculate how many tablets needed to deliver a target dose.

    Formula: tablet_required = strength_required/stock_tablet_strength
    All units must match before calling this function.
    """
    return strength_required/stock_tablet_strength

# === Main program ===


# Greeting anyone who use this calculator

print ("Welcome to Sophie's Drug calculator! Let's figure this out together.")
print () 

# Choose what one wants to calculate

print ("Choose what do you want to calculate?")
print ()
print (" 1, How much volume required")
print (" 2, How many tablets required")
print ()


# Choice of formulation


while True:
    choice  = input("Choose 1 or 2: ").strip()
    print ()
    

    if choice == "1":
    
          print("The formulation is: Volume required = (Strength required/Stock strength) * (Volume of stock/1)")
          print()

          print("Just a reminder! All numbers you put in must match with related units.")
          print()
    
          strength_required = only_number("What is the strength required? ")
          stock_strength = only_number("What is the Stock strength? ")
          volume_of_stock = only_number("What is the Volume of Stock? ")
          print()
    
          result = calculate_volume_required(strength_required, stock_strength, volume_of_stock)
          print(f"The volume required is: {result}")

          
        

    elif choice == "2":
    
          print("The formulation is: Tablet required = strength_required/stock_tablet_strength")
          print()
          print("Just a reminder! All numbers you put in must match with related units.")
          print()
    
          strength_required = only_number("What is the strength required? ")
          stock_tablet_strength = only_number("What is the stock tablet strength? ")
          print()

          
          result = calculate_tablet_required(strength_required, stock_tablet_strength)
          print()
    
          print(f"The number of tablet required is: {result}")

          
            

    else:
        print("Invalid choice! You need to only enter number '1' or '2' to make a choice.\n")
        continue

    break




print("Nice work. You have the correct dose now. \n")
print("Bye for now, until next time.")     







