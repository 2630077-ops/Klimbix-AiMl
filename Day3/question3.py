file = open("goals.txt", "w")
for i in range(1, 4):
    goal = input("Enter goal " + str(i) + ": ")
    file.write(goal + "\n")
file.close()

file = open("goals.txt", "r")
print("\nYour Goals:")
print(file.read())
file.close()
