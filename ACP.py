n = int(input("Enter a number: "))
odd_under_n = [i for i in range(n) if i % 2 == 1]
odd_numbers = [i for i in range(n+1) if i % 2 == 1]
print("Odd numbers under", n, ":", odd_under_n)
print("Odd numbers up to", n, ":", odd_numbers)
fruits = ["apple", "banana", "cherry", "date", "strawberry", "fig", "grape"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print("Original fruits:", fruits)
print("Fruits with first letter capitalized:", capitalized_fruits)