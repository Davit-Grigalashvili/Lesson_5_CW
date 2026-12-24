###################################################
#TASK 01
###################################################


# correct_pin = "5555"
# attempts = 3

# while attempts > 0:
#     pin = input("Enter your 4-digit PIN: ")

#     if pin == correct_pin:
#         print("Access granted!")
#         break
#     else:
#         attempts = attempts - 1
#         print("Incorrect PIN. Remaining attempts:", attempts)

#         if attempts == 0:
#             print("Card blocked!")


#########################################################
#Task 2
#########################################################

# n = int(input("Enter a positive integer: "))
# total = 0

# for i in range(1, n + 1):
#     if i % 2 == 0:
#         total = total + i

# print("The sum of even numbers from 1 to", n, "is:", total)

############################################################
#task 3
############################################################

text = input("Enter a string: ")
result = ""

for char in text:
    if char.isdigit():
        continue
    result = result + char

print(result)