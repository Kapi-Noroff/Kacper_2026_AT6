class UserInputValidator:
    def validate_positive_integers(self, values):
        valid_numbers = []

        for value in values:
            value = value.strip()

            if value.isdigit():
                number = int(value)

                if number > 0:
                    valid_numbers.append(number)

        print("Validation complete.")
        return valid_numbers
