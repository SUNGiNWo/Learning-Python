# # User Name 
# name = input("what is Your Name? ").strip().title()

# # split user's name into first name and last name 
# first , secound = name.split("")

# print(f"Hello, {first} {secound}", )  

from time import sleep 
# res means reset
color = {
    "black"         : "\033[30m",
    "blue"          : "\033[34m",
    "bold"          : "\033[1m",
    "bold_res"      : "\033[22m",
    "cyan"          : "\033[36m",
    "green"         : "\033[32m",
    "italics"       : "\033[3m",
    "italics_res"   : "\033[23m",
    "purple"        : "\033[35m",
    "red"           : "\033[31m",
    "res"           : "\033[0m",
    "underline"     : "\033[4m",
    "underline_res" : "\033[24m",
    "white"         : "\033[37m",
    "yellow"        : "\033[33m"
}

# name = input("Enter Name : ") 

# name.strip().title()

# # # print(f"Hello, {name} ")  

# # note = f"I Hate Love & I Love {name}.\nThanks Love For Me.\nI really Love {name}.\nBut My Life is So Different."  

# # for i in range(0,10) : 
# #     print("\n" , end="") 
    
# # for i in note : 
# #     print(f"{color["cyan"]}{i}{color["res"]}" ,   end="" , flush=True)
# #     sleep(0.5) 

# # for i in range(0,4) : 
# #     print("\n" , end="") 


# # sleep(5)

# Shayari = "\n\n\n\n\n\n\n\tis ishq ki kitaab se,\n\tbas do hi sabak yaad huye.\n\tkuch tum jaise aabaad huye,\n\tkuch ham jaise barbaad huye.\n\n\n\n"

# Shayari = Shayari.title()
# for i in Shayari :  
#     print(f"{color["cyan"]}{i}{color["res"]}" , end="", flush=True )  
#     sleep(0.5) 
    