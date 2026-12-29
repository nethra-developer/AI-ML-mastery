import re

url = input("What is your x url? ").strip()
username = re.sub(r"^https?://x\.com/", "", url)
print(f"Username: {username}")
