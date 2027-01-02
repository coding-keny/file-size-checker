import os
file_name = []
largest_size = -1
list_highest = {}
duplicated_files_list = {}
found = False
file_collector = []
counter = 0

selection = input("type all files to see all files storage it take or type the file name to see how much storage it take make sure you put the type for example if it a text file put .txt at the end and type duplicated files if you want to find duplicated files which are taking up your storage ")

if selection == "all files":
  for root, dirs, files in os.walk("C:\\"):
    for file in files:
      try:
        print("the location of the file is"+str(os.path.join(root, file)) +" and it has " + str(os.path.getsize(os.path.join(root, file))) +" bytes")
        list_highest["the location is "+os.path.join(root, file) +" and its bytes are"] = os.path.getsize(os.path.join(root, file))
      except (FileNotFoundError, PermissionError, OSError):
        pass

  list_highest = dict(sorted(list_highest.items(), key=lambda item: item[1], reverse=True))
  print("here the ranking for your files and how much data they contain also where they are from largest to smallest")

  for key, value in list_highest.items():
    counter += 1
    print("in "+str(counter) +" place")
    print(key, value)

elif selection == "duplicated files":
  print("finding duplicated files...")
  for root, dirs, files in os.walk("C:\\"):
    for file in files:
      try:
        os.path.getsize(os.path.join(root, file))
        file_name.append(root)
        file_collector.append(file)
      except (FileNotFoundError, PermissionError, OSError):
        print("sorry we cant access "+str(os.path.join(root, file)))
        if len(file_name) > len(file_collector):
          file_name.pop()

  for i in range(len(file_collector)-1):
    for j in range(i+1, len(file_collector)):
      try:
        if file_collector[i] == file_collector[j] and os.path.getsize(os.path.join(file_name[i], file_collector[i])) == os.path.getsize(os.path.join(file_name[j], file_collector[j])):
          duplicated_files_list["the location is "+os.path.join(file_name[i], file_collector[i]) +" and its bytes are"] = str(os.path.getsize(os.path.join(file_name[i], file_collector[i])))+" it duplicated with the file in "+os.path.join(file_name[j], file_collector[j])+" and it has "+str(os.path.getsize(os.path.join(file_name[j], file_collector[j])))+" bytes"
      except (FileNotFoundError, PermissionError, OSError):
        pass

  for key, value in duplicated_files_list.items():
    print(key, value)

  if not duplicated_files_list:
    print("no duplicated files found")

else:
  print("finding the files size...")
  for root, dirs, files in os.walk("C:\\"):
    for file in files:
      if selection in file:
        print(os.path.join(root, file))
        conferm = input("is this the file")
        if conferm == "yes":
          try:
            print("the file has "+str(os.path.getsize(os.path.join(root, file)))+" bytes")
            found = True
            break
          except (FileNotFoundError, PermissionError, OSError):
            print("sorry we cant access this file")
        else:
          print("sorry we will keep looking")
    if found:
      break

  if not found:
    print("the file was not found")