import random
from random import shuffle

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z',
           'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers = ['1','2','3','4','5','6','7','8','9','0']
symbols = ['!','@','#','$','%','^','&','*','_']

print("Welcome to Password Generator")
no_letters = int(input("How many letters do you want in your password?"))
no_numbers = int(input("How many numbers do you want in your password?"))
no_symbols = int(input("How many symbols do you want in your password?"))

password = []

for letter in range(no_letters):
    password.append(random.choice(letters))
for number in range(no_numbers):
    password.append(random.choice(numbers))
for symbol in range(no_symbols):
    password.append(random.choice(symbols))

random.shuffle(password)
print(password)

new_password = ""
for char in password:
    new_password += char

print(f"Your new password is: {new_password}")