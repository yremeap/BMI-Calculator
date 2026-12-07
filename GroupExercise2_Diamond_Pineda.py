print("Welcome! This is a BMI Calculator. Do you want to use the Metric or the Imperial English measurement system?")
system = input("Type 1 for Metric system and 2 for Imperial English system: ")
try:
    while True:
        if system == "1":
            height = float(input("Height in meters: "))
            weight = float(input("Weight in kilograms: "))
        
            if height<=0 or weight<=0:
                print("Please enter valid input.")
            
            BMI_Met=weight/height**2
        
            if BMI_Met<18.5:
                print("Your BMI is",BMI_Met,"you are underweight.")
            elif BMI_Eng>=18.5:
                print("Your BMI is",BMI_Met,"you are of normal weight.")
            elif BMI_Eng>=25:
                print("Your BMI is",BMI_Met,"you are overweight.")
            elif BMI_Eng>=30:
                print("Your BMI is",BMI_Met,"you are obese.")
            
            print("Thank you for using the BMI calc.")
            break
    
        elif system == "2":
            height = float(input("Height in inches: "))
            weight = float(input("Weight in pounds: "))
        
            if height<=0 or weight<=0:
                print("Please enter valid input.")
            
            BMI_Eng=703*(weight/height**2)
        
            if BMI_Eng<18.5:
                print("Your BMI is",BMI_Eng,"you are underweight.")
            elif BMI_Eng>=18.5:
                print("Your BMI is",BMI_Eng,"you are of normal weight.")
            elif BMI_Eng>=25:
                print("Your BMI is",BMI_Eng,"you are overweight.")
            elif BMI_Eng>=30:
                print("Your BMI is",BMI_Eng,"you are obese.")
            
            print("Thank you for using the BMI calc.")
            break
    
        else:
            print("Please enter valid input.")
            break
    
except:
    print("Invalid input entered. Try again!")