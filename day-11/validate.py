import re

email = input("Tell your email: ").strip()
if re.search(r"^\w+@\w+\.(com|edu|org)$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")