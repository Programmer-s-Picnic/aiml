marks = int(input("Enter marks: "))
if not 0 <= marks <= 100:
    raise ValueError("Invalid marks")
if marks >= 40:
    print("Pass")
else:
    print("Fail")
