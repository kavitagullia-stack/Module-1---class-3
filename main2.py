# Take an integer input from user
# Check if a number is greater than 50 or less than 50
# if a number is greater than 50 then check a number is odd or even
number=int(input("Enter a number:"))
if number>50:
    if number%2==0:
        print("The number is even and greater than 50")
    else:
        print("The number is odd and greater than 50") 
else:
    print("The number is less than or equal to 50")
