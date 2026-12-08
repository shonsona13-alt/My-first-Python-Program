test_dict = {"Codingal": 3, "is": 2, "best": 2, "For": 2, "Coding": 1}

print("Test Dictionary:", test_dict)

value = input("Enter the value you want to check the frequency of: ")

frequency = test_dict.get(value, 0)

print("Frequency:", frequency)