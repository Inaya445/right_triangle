print("Half Pyramid Patterns with stars.")
n = int(input("Enter the number of rows for the right triangle : "))
for i in range (n) : 
    for j in range (i+1) : 
        print("* ", end="")
    print()