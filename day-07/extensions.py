#ask and clean
file_name = input("What is the name of your file? ")
cleaned_file_name = file_name.strip().lower()

#check the end with each suffix
if cleaned_file_name.endswith(".png"):
    print("image/png")
elif cleaned_file_name.endswith(".jpg") or cleaned_file_name.endswith(".jpeg"):
    print("image/jpeg")
elif cleaned_file_name.endswith(".gif"):
    print("image/gif")
elif cleaned_file_name.endswith(".pdf"):
    print("application/pdf")
elif cleaned_file_name.endswith(".txt"):
    print("text/plain")
elif cleaned_file_name.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")
