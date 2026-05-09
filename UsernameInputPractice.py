#validate user input 
#                   - No more than 12 characters
#                   - No spaces
#                   - No Digits

username = input("Enter a username: ")



if len(username) > 12:
    print("Your username can't be over 12 characters")
elif not username.find(" ") == -1:
    print("Your username can't contain spaces")
elif not username.isalpha():
    print("Your username can't contain Digits")
else:
    print(f"Welcome {username}")