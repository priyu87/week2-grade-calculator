Student Grade Calculator - Week 2 Project

Project Overview
Student Grade Calculator** is a comprehensive Python application developed as part of Week 2 programming curriculum. It demonstrates mastery of control flow statements, data structures, loops, and error handling concepts.

Learning Objectives
- Implement conditional logic with if/elif/else statements
- Work with lists and list operations
- Use for and while loops effectively
- Apply error handling with try-except blocks
- Create formatted output displays
- Build interactive menu systems

Features

Core Features
- Multi-Student Processing: Handle any number of students
- Subject-wise Grading: Support for 5 subjects (customizable)
- Automated Grade Calculation: A-F grading with comments
- Statistical Analysis: Class averages, highest/lowest scores
- Ranking System: Automatic student ranking

Advanced Features
- Color-coded Output: Visual grade differentiation
- Interactive Menu: Multiple operation modes
- Student Search: Find specific student records
- File Export: Save results to text files
- Input Validation: Comprehensive error checking
- Data Persistence: Restart without losing data

Technical Implementation

1. Control Flow Structures
Conditional Statements
if average >= 90:
    return 'A'
elif average >= 80:
    return 'B'
 ... and so on

While Loops for Validation
while True:
    try:
        value = float(input(prompt))
        if 0 <= value <= 100:
            return value
    except ValueError:
        print("Invalid input!")

For Loops for Data Processing
for i in range(num_students):
    marks = []
    for subject in subjects:
        mark = get_valid_float(f"{subject}: ")
        marks.append(mark)