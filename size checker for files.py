import os
data_size = {}
file_name = []
higest_data = {}
largest_size = -1
found = False
selection = input("type all files to see all files storage  it take or type the file name to see how much storage it take make sure you put the type for example if it a text file put .txt at the end ")
if selection == "all files":
 for root, dirs, files in os.walk("C:\\"):
    for file in files:
        try:
         print(str(os.path.join(root, file)) +" and it has " + str(os.path.getsize(os.path.join(root, file))) +" bytes")
         list_data = list(data_size.values())
         data_size[os.path.join(root, file)] = os.path.getsize(os.path.join(root, file))
         try:
          if os.path.getsize(os.path.join(root, file)) > largest_size:
           higest_data.clear()
           higest_data[os.path.join(root, file)] = os.path.getsize(os.path.join(root, file))
           largest_size = os.path.getsize(os.path.join(root, file))
         except ValueError:
          if higest_data == {}:
            higest_data[os.path.join(root, file)] = os.path.getsize(os.path.join(root, file))
            largest_size = os.path.getsize(os.path.join(root, file))
        except (FileNotFoundError, PermissionError):
         pass
 print(higest_data)
else:
  for root, dirs, files in os.walk("C:\\"):
    for file in files:
         if selection in file:
          print(str(os.path.join(root, file)) +" and it has " + str(os.path.getsize(os.path.join(root, file))) +" bytes")
          conferm = input("is this the file")
          if conferm == "yes":
           found = True
           break
          elif conferm == "no":
            print("sorry i will keep searching")
  if not found:
   print("the file was not found")