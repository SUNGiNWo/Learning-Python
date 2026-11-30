# key word def 
# def name(perameter) : 
#       coder  

# name = input("Enter Name :")
# def hello(name) -> str : 
#     print(f"Hello, {name.strip().title()}") 

# hello(name) 


def main() : 
    number = input("Enter N : ")
    hello(number)
     
def hello(n)  : 
    print("Square Is:" , square(n)) 
    
def square(n=0) -> int : 
    return round(float(pow(float(n) , 2)) , 4) 

#   Power 2nd Method n*n | n**2 > always Right and working. 
# if __name__ == "__main__" : 
    # main()
    
