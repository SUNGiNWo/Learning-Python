# Pratice : 
def main() : 
    Name = input("Whats is Your First name?\n>>") 
    Name = Name.strip().capitalize() 
    print("Hello," , Name, sep=" 🧠 " , end="\n" , file=None)  
    # SUM & POW
    print("Finder a square Any Number," , sep="" , end="\n" , file=None , flush=False) 
    X = float(input("Enter Number :")) 
    print(f"\"Square\" of {X:.2f} :{power(X):,}") 

def power(X) -> float : 
    return float(round(pow(float(X) , 4))) 

main()