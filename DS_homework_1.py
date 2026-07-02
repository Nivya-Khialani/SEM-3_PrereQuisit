# Linear Search - Spam Detector

spam_list = ["abc@gmail.com", "spam123@gmail.com", "fake@gmail.com", "offer@gmail.com"]

email = input("Enter sender email: ")

found = False

for i in spam_list:
    if i == email:
        found = True
        break

if found:
    print("Spam Email")
else:
    print("Not Spam")