print("Okoro and son's companies limited")

gender = input("Are you he, she, or them😏?: ").lower()
age = int(input("Tell me, how old are you?: "))

if gender == "he":
    if age < 18 or age > 50:
        print("Oops, you are not eligible. ")
    elif 18 <= age <= 24:
        print("Yay!💃: catwalk to the customer care unit. ")
    elif 25 <= age <= 45:
        print("Hurray!🤭: forward march to the engineering unit. ")
    else:
        print("Aye🫡: jog to the security unit. ")
        
if gender == "she":
    
    if age < 18 or age > 50:
        print("Sorry darling😩: you are not eligible. ")
    elif 18 <= age <= 45:
        print("Clock it🤭: take your cute self to the customer care unit. ")
    else:
        print("Purr😍: your Highness, please walk to the admin unit. ")
        
if gender == "them":
    if age < 18 or age > 50:
        print("😒: About turn, you are not eligible. ")
    elif 18 <= age <= 31:
        print("😏: Explain your pronoun. ")
    else: 
        print("🤦‍♀️: . ")