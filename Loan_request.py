# Example of loan request simulation
credit_score= int(input("Enter the credit score:"))
match credit_score:
    case score if score >=750:
        print("Loan Approved!")
    case score if 650 <= score < 750:
        print("Loan Approved with a condition for now")
    case score if 550 <= score < 650:
        print("Loan requires manual review")
    case _:
        print("Your loan is rejected please!")