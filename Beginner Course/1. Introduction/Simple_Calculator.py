"""
Project 1: Simple Calculator

This program takes two numbers (received as text strings), and
converts them to floating point (decimal) numbers, then calculates
them. By default, it will add the numbers, but you can uncomment one
of the other lines at the bottom to perform other operations.
"""

# Display a welcome message
print("Hello! Welcome to the Python Calculator.")

# Get two numbers from the user (input() returns strings)
a = input("Enter first number: ")
b = input("Enter second number: ")

# Convert strings to floats
a = float(a)
b = float(b)

# Perform addition and show the result
print("Sum:", a + b)

# optional outputs (uncomment to try)
# print("Difference:", a - b)
# print("Product:", a * b)
# print("Quotient:", a / b)
# print("Floor division:", a // b)
# print("Remainder:", a % b)
# print("Power:", a ** b)
