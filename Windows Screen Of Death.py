valid = False

while not valid:
        
    try:
            num1 = int(input("Enter a number between 1 and 10: "))
            
            while num1%2 == 0:
    
    
                print("bye")    
    
            valid = True         
    except ValueError:

        print("An error occurred. Please try again.")