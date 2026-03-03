#The mean of 40 numbers is 38. Later on, I detected that I misread the number 56 as 36. Find the correct mean of given numbers.

mean = float(input("What is your mean?"))

totalNum = float(input("How many numbers were there?"))

originalValue = float(input("What was the original value of the number that you misread?"))

newValue = float(input("What was the actual value of the misread number?"))

answer = ((mean*totalNum) + (originalValue - newValue)) / totalNum

print(f"The actual mean is {answer}")