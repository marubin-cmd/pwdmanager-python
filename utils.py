import json
import time
path = r'pwdManager-python/passwords.json'

with open(path, 'r') as f:
    data = json.load(f)

# Add account
def addAccount():
    
        # account name, username, password
        name = input("\nEnter account name: ").lower()
        username = input("Enter username: ")
        password = input("Enter password: ")


        newacc = {

            "name": name,
            "username": username,
            "password": password

        }

        data['accounts'].append(newacc)

        with open(path, 'w') as f:
            json.dump(data, f, indent=4)
    

# View account
def viewAccount():

            print ("\n----------- My Accounts ----------")

            for num, item in enumerate(data['accounts']):
                print(f"Account number: {num + 1}")
                print(f"Name: {item['name']}")
                print(f"Username: {item['username']}")
                print(f"Password: {item['password']}")
                print(" ")


# Delete account
def deleteAccount():

        acc = input("Enter Account number or name to delete: ")

        accountList = data["accounts"]
        
        found  = False

        for num, item in enumerate(accountList):
            
            if acc.isdigit():
                if int(acc) == num + 1:
                    found = True
            
            elif acc.lower() == item['name'].lower():
                found = True


            if found: 
    
                print(f'Account number: {num + 1}'
                      f'\nName: {item["name"]}'
                      f'\nUsername: {item["username"]}'
                      f'\nPassword: {item["password"]}')
                
                ans = input("\nAre you sure you want to delete this account? (y/n): ")

                if ans.lower() == 'y':
                    del accountList[num]
                    
                    with open(path, 'w') as f:
                        json.dump(data, f, indent=4)
                    
                    print("Account deleted successfully.\n")

                else:
                    print("Account not deleted.\n")
                    break

# Update Account
def updateAccount():
    
    accList = data['accounts']

    acc = input("\nEnter the account number or name to update: ")
    found = False

    for num, item in enumerate(accList):
         
        if acc.isdigit():
            if int(acc) == num + 1:
                found = True
        
        elif acc.lower() == item['name'].lower():
                found = True

        if found:

            print(f"You are currently updating, {item['name']}")

            for key, value in item.items():
                 
                 newValue = input(f"Enter new value for {key}, current value {value}, leave blank to keep current value: ")

                 if newValue:
                      if isinstance(newValue, str):
                           newValue = newValue.lower()
                      
                      item[key] = newValue
                
                 else: 
                      item[key] = value

            break
        
    
    with open(path, 'w') as f:
         json.dump(data, f, indent=4)

             

# Search Account
def searchAccount():
     
    acc = input("\nEnter account name: ")

    accList = data['accounts']

    time.sleep(3)

    for item in accList:
         
        if acc == item['name']:
             print("Account found!\n")

             for key, value in item.items():
                  print(f"{key}: {value}")
        
        
                         
        

# def initialize():

#     with open(path, 'w') as f:
#         data = {
#             "accounts": [
#                 {
#                     "name": "google",
#                     "username": "John",
#                     "password": "123456"
#                 },

#                 {
#                     "name": "facebook",
#                     "username": "John",
#                     "password": "67890"
#                 },

#                 {
#                     "name": "twitter",
#                     "username": "John",
#                     "password": "abcde123"
#                 }

#             ]
#         }

#         json.dump(data, f, indent=4)
    

