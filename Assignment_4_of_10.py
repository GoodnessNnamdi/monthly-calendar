"""
prompt the user to enter five differenct numbers, one at a time.
compute the mean value = sum of the five numbers / 5
convert the mean to a string
then print the result.
"""

A = float(input("What would you like the first number to be?: "))
B = float(input("This your first number sha😒. Oya, input the second number: "))
C = float(input("Gently type the third number: "))
D = float(input("I know you're not done, let's have the fourth number🙄: "))
E = float(input("You can go crazy on the fifth number💃: "))

thelist = [A, B, C, D, E]
mean_value = (A + B + C + D + E) / len(thelist)
mean_value = str(mean_value)
print(mean_value)
print(type(mean_value))

