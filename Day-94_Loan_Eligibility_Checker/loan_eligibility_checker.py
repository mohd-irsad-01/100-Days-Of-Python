def get_applicant_details():
    name = input("Enter applicant name: ")

    try:
        age = int(input("Enter age: "))
        salary = float(input("Enter monthly salary: "))
        credit_score = int(input("Enter credit score: "))
        existing_loan = input("Do you have an existing loan? (yes/no): ").lower()

        if age <= 0 or salary < 0:
            raise ValueError("Age and salary must be valid.")

        if not 300 <= credit_score <= 900:
            raise ValueError("Credit score must be between 300 and 900.")

        if existing_loan not in ["yes", "no"]:
            raise ValueError("enter yes or no.")

        return {
            "name": name,
            "age": age,
            "salary": salary,
            "credit_score": credit_score,
            "existing_loan": existing_loan
        }

    except ValueError as error:
        print("Invalid input:", error)
        return None

def check_eligibility(applicant):
    if applicant["age"] < 21 or applicant["age"] > 60:
        return False

    if applicant["salary"] < 25000:
        return False

    if applicant["credit_score"] < 650:
        return False

    if applicant["existing_loan"] == "yes":
        return False

    return True

def calculate_loan_amount(salary):
    return salary * 12


def display_result(applicant):
    print("\n--- Loan Eligibility Result ---")
    print("Applicant:", applicant["name"])

    if check_eligibility(applicant):
        loan_amount = calculate_loan_amount(applicant["salary"])
        print("Status: Eligible")
        print("Estimated Loan Amount:", loan_amount)

    else:
        print("Status: Not Eligible")
        print("Loan application does not meet the demo criteria.")

def mani():
    applicant = get_applicant_details()
    if applicant is not None:
        display_result(applicant)

if __name__ == "__main__":
    mani()
