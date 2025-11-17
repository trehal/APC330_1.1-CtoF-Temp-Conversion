'''
Trevon Hall
Programing 1: Lesson 1.1
February 9th, 2025
'''

purpose_statement = "Welcome, this program is designed to"

#Notify User of Applications Function - Convert Fahrenheit to Celsius
print(purpose_statement, 'Convert Fahrenheit to Celsius')
print()

#Asks for temperature in Fahrenheit
user_temp = float(input("What is the temperature in Fahrenheit? "))

#Conversion from Fahrenheit to Celsius
print()
converted_temp = ((user_temp - 32) * 5/9)

#Display Result to User
print(user_temp, " Fahrenheit is equal to ", converted_temp, "Celsius.")