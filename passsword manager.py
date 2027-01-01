import random
password = input("give a passwaord or type generate password for a random secure one ")
lettlers = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
password_speling =["generate password","generate_password","Generate password","Generate Passwrd", "GENERATE PASSWORD"]
specail_char = ["!","£","$","%","*","(",")","^","~","#","@",":","?","/",";",",","`",]
counter = 0
#functions
def generate_password():
 global lettlers, specail_char
 length = random.randint(10,20)
 password = []
 for i in range(length):
  option = random.randint(1,4)
  if option == 1:
   password.append(str(random.randint(1,9)))
  elif option  == 2:
   password.append(lettlers[random.randint(0,len(lettlers)-1)])
  elif option == 3:
   password.append(random.choice(lettlers).upper())
  elif option == 4:
   password.append(specail_char[random.randint(0,len(specail_char)-1)])
 password = "".join(password)
 return password

def password_checker(num_safty, passed, str_safty, specail_safty, capital_safety, lower_safety, feture_on):
 global specail_char
 global counter
 global password
 for i in password:
  try:
   if int(i) == int(i):
    num_safty += 1
  except ValueError:
   if i in specail_char:
    specail_safty += 1
   elif i == i.upper() and i != " " and not i in specail_char:
     capital_safety += 1
     str_safty += 1
   elif i != " " and not i in specail_char:
    lower_safety += 1
    str_safty += 1
 num = 5
 run = True
 if feture_on == True:
  print("running test to see if the passwrod is secure")
  if len(password) > num:
   print("passed the lenth of 6 characters in the password")
  else:
   print("failed, the lenth of the password need to be at leased 6 character in the password")
  while run:
   if len(password) > num:
    num = num+4
    passed += 1
   else:
    run = False
  if num_safty > 1:
    passed += 1
    print("passed having at lease 2 number in the password")
  else:
    print("faied by not having 2 number in the password")
  if str_safty > 1:
   passed += 1
   print("passed having at leased 2 letters in the password")
  else:
   print("failed the test of having at leased 2 letters in the password")
  if specail_safty >= 1:
   passed += 1
   print("passed having at leased 1 special letters in the password")
  else:
   print("failed the test of having atleased 1 special letter in password")
  if lower_safety > 1:
   passed +=  1
   print("passed the test having at leased 2 lower case letter")
  else:
   print("failled by not having 2 lowercase letter")
  if capital_safety > 1:
   passed += 1
   print("passed by having 2 capital letter")
  else:
   print("failed by not having 2 capital letter in the password")

  if passed < 4:
   print("not secure")
  elif passed <= 5:
   print("it secure but could have some impeovements")
  else:
   print("very secure")
 else:
  while run:
   if len(password) > num:
    num = num+4
    passed += 1
   else:
    run = False
  if num_safty > 1:
    passed += 1
  if str_safty > 1:
   passed += 1
  if specail_safty >= 1:
   passed += 1
  if lower_safety > 1:
   passed +=  1
  if capital_safety > 1:
   passed += 1

  if passed < 5:
   counter += 1
   if counter < 800:
     generate_password()
     password_checker(0, 0, 0, 0, 0, 0, False)
  else:
   print("your password is " + str(password))
   print(passed)
def passowrd_path():
 global password
 global password_speling
 if password in password_speling:
  generate_password()
  password = generate_password()
  password_checker(0, 0, 0, 0, 0, 0, False)
 else:
  password_checker(0, 0, 0, 0, 0, 0, True)

#actaul code
passowrd_path()
run2 = True
while run2:
 change = input("are you sure you want to save this password or try agian type yes or no ")
 if change == "no":
  password = input("give a passwaord or type generate password for a random secure one ")
  passowrd_path()
 elif change == "yes":
  password_save = open("password_saved_file", "a")
  password_save.write(password_save.write(password + "\n"))
  password_save.close()
  run2 = False