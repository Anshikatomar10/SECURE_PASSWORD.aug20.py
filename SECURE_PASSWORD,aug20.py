# The secure password filter 
# a quick program to check if a new password is safe enough to use 
#RULES = must be long enough (atleast 8 charracters ) 
#2. cannot have the username in it .

user_name = input("enter user name ")
password = input("enter a secure password ")

if( not any(word in password for word in user_name.split()) and len(password)>8 ):
    print("password granted ") 
else:
    print("password not secure enough ,password >8 ", "\ntry another passwod ")    
