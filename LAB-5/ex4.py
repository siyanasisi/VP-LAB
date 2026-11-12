class LowCreditScoreException(Exception):
    pass


class MaxLoanExceededException(Exception):
    pass


class LoanApplication:
    def __init__(self, applicant_name, credit_score, monthly_income, requested_amount):
        self.applicant_name = applicant_name
        self.credit_score = credit_score
        self.monthly_income = monthly_income
        self.requested_amount = requested_amount

    def evaluate_application(self):
        if self.credit_score < 500:
            raise LowCreditScoreException("Credit score is too low!")

        max_loan = self.monthly_income * 10

        if self.requested_amount > max_loan:
            raise MaxLoanExceededException("Requested loan is too high")

        return "Loan approved"


applications = [
    LoanApplication("Ivan", 700, 2000, 10000),
    LoanApplication("Maria", 400, 2500, 5000),
    LoanApplication("Peter", 650, 1000, 15000)
]

for application in applications:
    try:
        print(application.applicant_name)
        print(application.evaluate_application())

    except LowCreditScoreException as e:
        print("Error:", e)

    except MaxLoanExceededException as e:
        print("Error:", e)

    else:
        print("Application successful")

    finally:
        print("Application checked.\n")
