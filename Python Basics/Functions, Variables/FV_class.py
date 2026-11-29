# function & variables  

# name is a variable then store a value.   
name = input("What is your name ? ") 

# method on String Data type of sting 
name = name.strip()             # Remove starting and ending spacing 
name = name.upper()             #  ALL char UPPER case. 
name = name.title()             # Create a title Text . 
name = name.capitalize()        #  1st letter captial  
name = name.lower()             # lower case all char change . 
first , secount = name.split()  # split   

# print(f"{first}")
# Variable use and print 
print(f"Hello, {name}") 
print()