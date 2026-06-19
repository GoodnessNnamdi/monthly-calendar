#loop through rows (2 to 12)
for row in range(2, 12):
    #loop through columns (multipliers 2 to 12)
    for col in range(2, 12):
        # calculate product of row and column
        product = row * col
        #print with a tab space (\t) instead of a new line
        print(f"{product}\t", end="")
    print()