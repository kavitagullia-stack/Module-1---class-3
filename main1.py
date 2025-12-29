#take two from a user weight in kg and height in cm 
# calculate the BMI using formula BMI = weight/(height/100)**2
#if BMI<18.5 print "underweight"
#if BMI<24.9 print "healthy"
#if BMI<29.9 print "overweight"
#if BMI<34.9 print " sevearly overweight"
#if BMI<39.9 print "Obese"
#else print "severely obese"
weight = float(input("Enter your Weight in KG"))
height = float(input("Enter your Height in CM"))
BMI = weight / (height/100)**2
if BMI < 18.5:
    print("underweight")
elif BMI < 24.9:
    print("healthy")
elif BMI < 29.9:
    print("overweight")
elif BMI < 34.9:
    print("severely overweight")
elif BMI < 39.9:
    print("obese")
else:
    print("severely obese")
    