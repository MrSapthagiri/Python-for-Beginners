# print("Hello, World!");

# Employee = "Giri"
# print(Employee)

# #type 


# for i in range(3, 0, -1):
    # print(f"Ex 5: Countdown: {i}")

count = 6
while count > 8:
    print(f"Ex 1: Countdown... {count}")
    count -= 1  # Crucial! We must update the variable so the loop eventually ends.
print("Ex 1: Liftoff!")

word = ""
while len(word) < 5:
    word += "A"
print(f"Ex 2: Word is {word}")