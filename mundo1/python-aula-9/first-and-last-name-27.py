name = str(input("Type your full name: "))

print("Your first name is: {}".format(name.split()[0]))
print("Your last name is: {}".format(name.split()[len((name.split()))-1]))
