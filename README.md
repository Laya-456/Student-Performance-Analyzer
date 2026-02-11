# Student Performance Analyzer

## Project Description
Student Performance Analyzer is a simple Python program that processes student marks, classifies them into performance categories, and generates a summary report. The program also includes a personalized logic feature based on the user's registration number.

This project was developed as part of a Python programming challenge using only basic concepts such as lists, loops, and conditional statements.

---
## Features

- Accepts marks of N students as input
- Stores marks using Python lists
- Classifies marks into categories:
  - Excellent
  - Very Good
  - Good
  - Average
  - Fail
  - Invalid
- Counts:
  - Total Valid Students
  - Total Failed Students
- Implements personalized logic based on user registration number
- Displays final modified marks list

---
## Technologies Used

- Python Programming Language
- Basic Python Concepts:
  - for loops
  - lists
  - conditional statements
  - strings

---
## Classification Rules

| Marks Range | Category   |
|-------------|------------|
| 90 – 100    | Excellent  |
| 75 – 89     | Very Good  |
| 60 – 74     | Good       |
| 40 – 59     | Average    |
| 0 – 39      | Fail       |
| <0 or >100  | Invalid    |

---
## Personalized Logic

This program includes a unique personalized logic:

1. regno is initialised to last 2 digits of the registration number.
2. Sum of those digits is calculated.
3. For each valid mark:
   - Remainder of mark with digit sum is found.
   - The remainder is added to the original mark.
4. Invalid marks remain unchanged.
5. Final updated marks list is displayed.

---
## Sample Output

Example Input:
Marks: [95, 82, 67, 45, 30]

Example Output:
- 95 -> Excellent
- 82 -> Very Good
- 67 -> Good
- 45 -> Average
- 30 -> Fail
- Total Valid Students: 5
- Total Failed Students: 1
- Final personalized marks list: [modified values]
   
---
## Learning Outcomes

- Handling user input in Python  
- Working with lists and loops  
- Using conditional statements effectively  
- Implementing logic without built-in shortcuts  
- Developing personalized program behavior  
