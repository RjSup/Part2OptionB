# ----------------------------------------------------------
# Part 2: Practical Development Task
# ----------------------------------------------------------
# Simple ChatBot Logic
#
# 1. User inputs a reference (which is checked against the DB)
# 2. User inputs an intent (which is matched against all possible intents)
# 3. The program then matches the intent and performs the operation
# 4. A reason is given for the update of data
# 5. The data has been modified correctly
# ----------------------------------------------------------

# User DB example
users = {
    "user1": {
        "name": "Ryan James", 
        "email": "ryanjames@email.com", 
        "phone": "07384957382"},
    "user2": {
        "name": "Ryan Notjames", 
        "email": "NotRyanJames@email.com", 
        "phone": "07384950000"},
    "user3": {
        "name": "Jane James", 
        "email": "JaneJames@email.com", 
        "phone": "07000000000"}
}

# Detect the users intent based on keywords
def detect_intent(user_input):
    """
    Rule based system matching keywords to user requests.
    Can be replaced with NLP to understand intent, recognize synonyms, and handle phrasing.
    For example: "Can you show me the users email?" → interpreted as 'view' intent without needing exact keywords.
    """
    user_input = user_input.lower()
    if "update" in user_input or "change" in user_input:
        return "update"
    elif "view" in user_input or "show" in user_input:
        return "view"
    elif "help" in user_input:
        return "help"
    elif "exit" in user_input or "quit" in user_input:
        return "exit"
    else:
        return "unknown"


def validate_name(name):
    # Name must not be empty and must have at least 3 characters
    return name.strip() != "" and len(name.strip()) >= 3


def validate_email(email):
    # Checks for basic email format ('@' and '.')
    return "@" in email and "." in email


def validate_phone(phone):
    # Ensures phone number contains exactly 11 digits.
    return phone.isdigit() and len(phone) == 11


def bot():
    print("Welcome to User Operations BOT")

    try:
        # Get user reference and check existence
        user_id = input("Enter user reference: ").strip().lower()  # convert to lowercase for DB keys

        # Ensure input is not empty
        if not user_id:
            print("Error: User reference cannot be empty.")
            return
        
        # Lookup user in the DB
        user = users.get(user_id)

        # Ensure user exists
        if not user:
            print(f"Error: User '{user_id}' not found.")
            return
        
        # Display initial user data for confirmation
        print("\nUser Found:")
        for key, value in user.items():
            print(f"{key}: {value}")
        
        # Loop to allow multiple actions without restarting the bot
        while True:
            request = input("\nEnter request ('exit' to quit): ").strip()

            # Ensure user actually entered a request
            if not request:
                print("Error: No request was entered")
                continue
            
            # Detect intent
            intent = detect_intent(request)

            # View user info
            if intent == "view":
                print("\nUser Info:")
                for key, value in user.items():
                    print(f"{key}: {value}")

            # Update user info
            elif intent == "update":
                field = input("Which field do you want to update? (name/email/phone): ").strip().lower()

                # Check field exists in user DB
                if field not in user:
                    print(f"Error: Field '{field}' is invalid. Must be name, email, or phone.")
                    continue
                
                # Ask for updated data value
                new_value = input("Enter new value: ").strip()

                # Prevent empty updates
                if not new_value:
                    print("Error: New value cannot be empty.")
                    continue
                
                # Field specific validation
                if field == "email" and not validate_email(new_value):
                    print("Error: Invalid email format.")
                    continue
                elif field == "phone" and not validate_phone(new_value):
                    print("Error: Invalid phone number; must be 11 digits.")
                    continue
                elif field == "name" and not validate_name(new_value):
                    print("Error: Invalid name; must be at least 3 characters.")
                    continue

                # Require reason for change for accountability
                reason = input("Enter reason for making this change: ").strip()
                if not reason:
                    print("Error: A reason for the change is required.")
                    continue

                # Apply update and show confirmation
                old_value = user[field]
                user[field] = new_value
                print("\nUpdate Successful")
                print(f"Field: {field}")
                print(f"Old Value: {old_value}")
                print(f"New Value: {new_value}")
                print(f"Reason: {reason}")

            elif intent == "help":
                print("This bot allows you to view or update user data (or type 'exit' to quit).")

            elif intent == "exit":
                print("Exiting. Goodbye!")
                break

            else:
                print("Sorry, that request was misunderstood or not possible.")  

    except Exception as e:
        print("An unexpected error occurred:", str(e))

bot()
