def calculate_emi(principal, annual_rate, tenure):
    monthly_rate = annual_rate / (12 * 100)

    if monthly_rate == 0:
        emi = principal / tenure
    else:
        emi = (
            principal * monthly_rate *
            (1 + monthly_rate) ** tenure
        ) / (
            (1 + monthly_rate) ** tenure - 1
        )

    return round(emi, 2)


def calculate_total_payable(emi, tenure):
    return round(emi * tenure, 2)


def calculate_total_interest(total_payable, principal):
    return round(total_payable - principal, 2)


def check_eligibility(emi, monthly_income):
    maximum_emi = monthly_income * 0.40

    if emi <= maximum_emi:
        return True, maximum_emi
    else:
        return False, maximum_emi


def calculate_loan():

    print("===== BANK LOAN CALCULATOR =====")

    try:
        principal = float(input("Enter loan amount: "))
        annual_rate = float(input("Enter annual interest rate: "))
        tenure = int(input("Enter loan tenure in months: "))
        monthly_income = float(input("Enter monthly income: "))

    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    # Input Validation

    if principal <= 0:
        print("Invalid loan amount. Enter a positive amount.")
        return

    if annual_rate < 0 or annual_rate > 30:
        print("Invalid interest rate. Enter between 0 and 30.")
        return

    if tenure < 1 or tenure > 360:
        print("Invalid tenure. Enter between 1 and 360 months.")
        return

    if monthly_income <= 0:
        print("Invalid monthly income. Enter a positive amount.")
        return

    # EMI Calculation

    emi = calculate_emi(principal, annual_rate, tenure)

    # Total Calculations

    total_payable = calculate_total_payable(emi, tenure)

    total_interest = calculate_total_interest(
        total_payable, principal
    )

    # Loan Eligibility Check

    eligible, maximum_emi = check_eligibility(
        emi, monthly_income
    )

    # Display Output

    print("\n===== LOAN DETAILS =====")

    print(f"EMI: Rs. {emi:.2f}")
    print(f"Total Payable: Rs. {total_payable:.2f}")
    print(f"Total Interest: Rs. {total_interest:.2f}")

    if eligible:
        print("Eligible: Yes")
    else:
        print(
            f"Maximum allowed EMI (40% of income): "
            f"Rs. {maximum_emi:.2f}"
        )
        print("Loan not eligible: EMI exceeds the allowed limit.")


# Main Program

if __name__ == "__main__":
    calculate_loan()
