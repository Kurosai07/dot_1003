'''name = input("Please input an argument: ")
def greet(name):
    print(f"Hello {name}")
greet(name)'''

'''name = input("Please input an argument: ")
def greet(name):
    return f"Hello {name}"
print(greet(name))'''

'''def sum(arg1, arg2):
    return arg1 + arg2 
result = sum(5, 3)
print(result)'''

'''def greet(input_name):
 print(f"Hi {input_name}")
greet("Andrew Ryan")
greet("Gordon Freeman")'''

'''def mean(arg1, arg2, arg3):
    return (arg1 + arg2 + arg3)/3
result = mean(3,2,1)
print(result)'''


'''my_flag = True
while my_flag:
    name = input("Say my name: ")   
    if name == "Heisenberg":
     my_flag = False
     print("You're goddamn right")'''

'''my_flag = True
password = input("Enter your password: ")
while my_flag:
 re_password = input("Enter again: ")
 if password == re_password:
  print("Your password matches and account created succesfully")
  my_flag = False
 else: 
  print("They are not the same")'''

'''countdown = int(input("Please enter a number: "))
while countdown > 0:
 print(countdown)
 countdown -= 1
print("Kaboom!")
'''

my_flag = False 
true_password = "12345678"
attempt_counter = 0
max_attempt = 3
while attempt_counter < max_attempt:
    attempt = input("Password: ")
    if attempt == true_password:
        print("Welcome")
        my_flag = True
    else:
        attempt_counter += 1
        if attempt_counter == max_attempt:
            print("Incorrect Password. Exterminate...")
        else:
            print("Try again")
