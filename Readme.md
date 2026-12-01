## **Rebuilding confidence through action**, not relearning everything from scratch.

## 1: Variables & Basic Output

**Review**

- Variables
- Data types (int, float, str, bool)
- `print()`

**Practice**

```Python
name = "Alex"
age = 25

print(f"My name is {name} and I am {age} years old.")
```

**Mini Challenge** Create an "About Me" program that displays:

- Name
- Age
- Favorite hobby
- Dream job

---

## 2: User Input

**Review**

- `input()`
- Type conversion (`int()`, `float()`)

**Practice**

```Python
age = int(input("Enter your age: "))
print(age + 1)
```

**Mini Challenge** Build a simple age calculator that tells the user how old they'll be in 5 years.

---

## 3: Conditions

**Review**

- `if`
- `elif`
- `else`

**Practice**

```Python
age = 20

if age >= 18:
    print("Adult")
else:
    print("Minor")
```

**Mini Challenge** Create a password checker.

Requirements:

- Correct password → Access Granted
- Wrong password → Access Denied

---

## 4: Loops

**Review**

- `for`
- `while`

**Practice**

```Python
for i in range(1, 6):
    print(i)
```

**Mini Challenge** Print:

- Numbers 1\-100
- Even numbers only
- Multiplication table for 7

---

## 5: Functions

**Review**

- Defining functions
- Parameters
- Return values

**Practice**

```Python
def square(number):
    return number * number

print(square(4))
```

**Mini Challenge** Create:

- Addition function
- Subtraction function
- Multiplication function

---

## 6: Lists

**Review**

- Create lists
- Append items
- Access items
- Loop through lists

**Practice**

```Python
fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)
```

**Mini Challenge** Create a shopping list manager:

- Add items
- Display items

---

## 7: Project 1

### Number Guessing Game

Requirements:

- Generate a secret number
- User guesses
- Tell them higher or lower
- Continue until correct

**Goal** Combine:

- Variables
- Loops
- Conditions
- Input

---

## 8: Dictionaries

**Review**

```Python
student = {
    "name": "Emma",
    "age": 22
}
```

**Mini Challenge** Create a contact book with:

- Name
- Phone number

Display all contacts.

---

## 9: Strings

**Review**

- `.upper()`
- `.lower()`
- `.replace()`
- `.split()`

**Mini Challenge** Build a word counter.

Input:

```Python
I love learning Python
```

Output:

```Python
4 words
```

---

## 10: Error Handling

**Review**

```Python
try:
    number = int(input())
except ValueError:
    print("Enter a number")
```

**Mini Challenge** Calculator with error handling.

---

## 11: Files

**Review**

```Python
with open("notes.txt", "w") as file:
    file.write("Hello")
```

**Mini Challenge** Create a note\-taking app:

- Save notes
- Read notes

---

## 12: Modules

**Review**

```Python
import random
import datetime
```

**Mini Challenge** Build:

- Dice roller
- Random quote picker

---

## 13: Project 2

### Personal Expense Tracker

Features:

- Add expense
- Show expenses
- Calculate total spending

Example:

```Python
Coffee: 4
Lunch: 12
Book: 20
```

Total:

```Python
36
```

---

## 14: Final Confidence Project


### A: To\-Do List

- Add tasks
- View tasks
- Remove tasks

### B: Contact Manager

- Add contacts
- Search contacts
- Delete contacts

### C: Habit Tracker

- Add habits
- Mark completed
- View progress

---

# Daily Success Rule

At the end of every session, answer these 3 questions:

1. What did I build today?
2. What confused me?
3. What did I learn?

If you can build something, even a tiny script, **you're making progress**.

Also, don't try to memorize syntax. Keep the Python documentation, Google, or Copilot open. Professional developers look things up every day. The goal of these projects is to rebuild the habit of solving problems with Python, not to prove you can remember every detail from memory. 🐍💪

