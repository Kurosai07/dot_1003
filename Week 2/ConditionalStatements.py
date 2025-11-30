##fahrenheit = input("Please type in a temperature in Fahrenheit")
##fahrenheitvalue = int(fahrenheit)
##celciusvalue = (fahrenheitvalue - 32) * 5/9
##print(f"{fahrenheitvalue} degrees Fahrenheit equals {celciusvalue} degrees Celcius")
##if celciusvalue > 30:
##   print("Huff! It's hot in here")
##else:
##   print("Brr! It's cold in here")

##hourlywage = input("Please type in your hourly wage")
##hourwork = input("Please type in how many hours you worked")
##dayofweek = input("Please type in which day of the week you worked")
##hourlywagevalue = float(hourlywage)
##hourworkvalue = float(hourwork)
##dailywage = hourlywagevalue * hourworkvalue
##print(f"Hourly wage: {hourlywagevalue}")
##print(f"Hours worked: {hourworkvalue}")
##print(f"Day of the week: {dayofweek}")
##if dayofweek == "Sunday":
##   print(f"Daily wages: {dailywage*2}")
##else:
##   print(f"Daily wages: {dailywage}")

##age = input("How old are you? ")
##agevalue = int(age)
##if 18 > agevalue:
##    print("You can't play Dark Souls")
##elif agevalue >= 44:
##    print("You are too old for this shit")
##else:
##    print("Here is Dark Souls lol")

'''first = input("Type the first number: ")
second = input("Type the second number: ")
firstnum = int(first)
secondnum = int(second)
if firstnum > secondnum:
    print(f"First number is greater ({first}>{second})")
elif secondnum > firstnum:
    print(f"Second number is greater ({second}>{first})")
elif firstnum == secondnum:
    print(f"They are equal ({first}={second})")
'''

'''first = input("Type the first word: ")
second = input("Type the second word: ")
if first > second:
    print(f"{first} comes alphabetically last")
elif second > first:
    print(f"{second} comes alphabetticaly last")
else:
    print("These are the same!")'''

'''users_group = input("Which group do you belong? ")
groups = ["Cleaners", "Raiders", "Hell Guards"]
if users_group in groups:
    print("You belong to a Gachiakuta faction")
else:
    print("Nope! You don't belong to any factions in Gachiakuta") 
'''

'''points = int(input("How many points [0-100]: "))
if points < 0:
    print("You what?")
elif 50 > points >= 0:
    print("Fail")
elif 60 > points >= 50:
    print("1")
elif 70 > points >= 60:
    print("2")
elif 80 > points >= 70:
    print("3")
elif 90 > points >= 80:
    print("4")
elif 100 >= points >= 90:
    print("5")
else:
    print("impossible!!!")'''


'''number = int(input("Enter number: "))
if number % 3 == 0 and number % 5 == 0:
  print("FizzBuzz")
elif number % 5 == 0:
  print("Buzz")
elif number % 3 == 0:
  print("Fizz")'''

'''number = int(input("Please type in a number: "))
if number > 0 and number % 2 == 0:
 print("The number is even")
elif number % 2 == 1:
 print("The number is odd")
else:
 print("The number is negative or zero")'''

'''year = int(input("Please type in a year: "))
if year % 4 == 0:
  if year % 100 == 0 and year % 400 == 0:
   print("That year is a leap year.")
  if year % 100 == 0 and year % 400 != 0:
   print("That year is not a leap year.")
  if year % 100 != 0:
   print("That year is a leap year.")
else:
 print("That year is not a leap year.")
'''