from user_input_validator import UserInputValidator

validate1 = UserInputValidator()
validate2 = UserInputValidator()

numbers1 = ["1", "12", "0", "-3", "a"]
numbers2 = ["2", "21", "-0", "1", "-b"]

result1 = validate1.validate_positive_integers(numbers1)
result2 = validate2.validate_positive_integers(numbers2)

print("For list 1:", validate1.validate_positive_integers(numbers1))
print("For list 2:", validate2.validate_positive_integers(numbers2))
