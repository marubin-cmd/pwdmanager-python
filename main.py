# Password Manager Project

import time
import json
import utils
import sys


    # Add account
    # View account
    # Update account
    # Delete account
    # Search account
    # Exit

while True:
        
        print ("\n\n----- Password Manager -----")
        
        print("1. Add account")
        print("2. View account")
        print("3. Update account")
        print("4. Delete account")
        print("5. Search account")
        print("6. Exit")

        try:

            choice = int(input("\nChoose an option: "))

            if choice == 1:
                utils.addAccount()

            elif choice == 2:
                utils.viewAccount()

            elif choice == 3:
                utils.updateAccount()

            elif choice == 4:
                utils.deleteAccount()

            elif choice == 5:
                utils.searchAccount()

            if choice == 6:
                print("Exiting...")
                time.sleep(3)
                sys.exit()

        except ValueError as e:
            print("Invalid input. Please try again.")
            continue



