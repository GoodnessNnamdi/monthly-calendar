A = float(input("Enter number A: "))
B = float(input("Enter number B: "))

if A > B:
    diff = A - B
    print(f"{A} - {B} = {diff}")
elif B > A:
    diff2 = B - A
    print(f"{B} - {A} = {diff2}")
else:
    print("A and B are the same.")
