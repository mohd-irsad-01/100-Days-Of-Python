def validate_email(email):
    email = email.strip()

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    if not username:
        return False

    if not username.replace(".", "").replace("_", "").replace("-", "").isalnum():
        return False

    valid_domain = ["gmail.com", "yahoo.com", "outlook.com"]

    if domain not in valid_domain:
        return False

    return True

def validate_mobile(mobile):
    mobile = mobile.strip()
    return mobile.isdigit() and len(mobile) == 10

def main():
    print("--- CONTACT VALIDATOR ---")

    email = input("Enter your email: ")
    mobile = input("Enter your moblile: ")

    print("--- VALIDATION RESULT ---")

    if validate_email(email):
        print("Email: Valid")
    else:
        print("Email: Invalid")

    if validate_mobile(mobile):
        print("Mobile: Valid")
    else:
        print("Mobile: Invalid")

if __name__ == "__main__":
    main()
