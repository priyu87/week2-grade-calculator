"""
Student Grade Calculator
Author: Priyadharshini
Date: 15.12.2025
Week 2 Project - Control Flow & Data Structures

This program calculates grades for multiple students, stores results in lists,
performs statistical analysis, and displays formatted output. It demonstrates
mastery of conditionals, lists, loops, and error handling concepts.
"""

import os
import sys

# ============================================================================
# GRADING SYSTEM FUNCTIONS
# ============================================================================

def calculate_grade(average):
    """
    Calculate grade and comment based on average marks.
    Demonstrates if/elif/else conditional statements.
    """
    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!', '🟢'
    elif average >= 80:
        return 'B', 'Very Good! You\'re doing well.', '🟡'
    elif average >= 70:
        return 'C', 'Good. Room for improvement.', '🟠'
    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.', '🔴'
    else:
        return 'F', 'Failed. Please seek help from teacher.', '❌'

def get_grade_color(grade):
    """Return color code for grade display"""
    color_codes = {
        'A': '\033[92m',  # Green
        'B': '\033[93m',  # Yellow
        'C': '\033[33m',  # Orange
        'D': '\033[91m',  # Light Red
        'F': '\033[31m',  # Red
    }
    return color_codes.get(grade, '\033[0m')

# ============================================================================
# INPUT VALIDATION FUNCTIONS
# ============================================================================

def get_valid_integer(prompt, min_val=1, max_val=100):
    """
    Get a valid integer within specified range.
    Demonstrates while loops and error handling with try-except.
    """
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Please enter a number between {min_val} and {max_val}")
        except ValueError:
            print("❌ Invalid input! Please enter a whole number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Exiting...")
            sys.exit(0)

def get_valid_float(prompt, min_val=0, max_val=100):
    """
    Get a valid float within specified range.
    Demonstrates while loops and error handling.
    """
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Please enter a number between {min_val} and {max_val}")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Exiting...")
            sys.exit(0)

def get_valid_name(prompt):
    """Get a valid non-empty student name"""
    while True:
        name = input(prompt).strip()
        if name:
            return name.title()
        else:
            print("❌ Name cannot be empty!")

# ============================================================================
# DATA COLLECTION FUNCTIONS
# ============================================================================

def collect_student_data():
    """
    Collect data for all students.
    Demonstrates list operations and for loops.
    """
    print("\n" + "="*60)
    print("📝 STUDENT DATA ENTRY")
    print("="*60)
    
    # Get number of students with validation
    num_students = get_valid_integer("How many students to process? ", 1, 50)
    
    # Initialize lists to store data
    student_names = []
    student_marks = []  # Will store lists of marks for each student
    subjects = ["Math", "Science", "English", "History", "Computer Science"]
    
    print(f"\nEach student will have {len(subjects)} subjects")
    
    # Collect data for each student using for loop
    for i in range(num_students):
        print(f"\n{'═'*30}")
        print(f"📋 STUDENT {i+1} of {num_students}")
        print('─'*30)
        
        # Get student name
        name = get_valid_name(f"Student {i+1} name: ")
        student_names.append(name)
        
        # Get marks for each subject
        marks = []
        print(f"\nEnter marks for {name} (0-100):")
        for subject in subjects:
            mark = get_valid_float(f"  {subject}: ", 0, 100)
            marks.append(mark)
        
        student_marks.append(marks)
        print(f"✓ Data collected for {name}")
    
    return student_names, student_marks, subjects

# ============================================================================
# CALCULATION FUNCTIONS
# ============================================================================

def calculate_results(student_names, student_marks, subjects):
    """
    Calculate grades and statistics for all students.
    Demonstrates list comprehensions and mathematical operations.
    """
    student_results = []
    all_averages = []
    
    # Process each student's data
    for i, (name, marks) in enumerate(zip(student_names, student_marks)):
        # Calculate average
        average = sum(marks) / len(marks)
        
        # Get grade and comment
        grade, comment, emoji = calculate_grade(average)
        
        # Calculate subject grades
        subject_grades = []
        for mark in marks:
            if mark >= 90:
                subject_grades.append('A')
            elif mark >= 80:
                subject_grades.append('B')
            elif mark >= 70:
                subject_grades.append('C')
            elif mark >= 60:
                subject_grades.append('D')
            else:
                subject_grades.append('F')
        
        # Store student results
        student_results.append({
            'name': name,
            'marks': marks,
            'average': average,
            'grade': grade,
            'comment': comment,
            'emoji': emoji,
            'subject_grades': subject_grades,
            'rank': 0  # Will be calculated later
        })
        
        all_averages.append(average)
    
    # Calculate ranks
    sorted_indices = sorted(range(len(all_averages)), 
                          key=lambda k: all_averages[k], 
                          reverse=True)
    
    for rank, idx in enumerate(sorted_indices, 1):
        student_results[idx]['rank'] = rank
    
    # Calculate class statistics
    if all_averages:
        class_stats = {
            'total_students': len(student_names),
            'class_average': sum(all_averages) / len(all_averages),
            'highest_average': max(all_averages),
            'lowest_average': min(all_averages),
            'highest_student': student_names[all_averages.index(max(all_averages))],
            'lowest_student': student_names[all_averages.index(min(all_averages))],
            'grade_distribution': {}
        }
        
        # Count grade distribution
        for result in student_results:
            grade = result['grade']
            class_stats['grade_distribution'][grade] = \
                class_stats['grade_distribution'].get(grade, 0) + 1
    
    return student_results, class_stats

# ============================================================================
# DISPLAY FUNCTIONS
# ============================================================================

def display_detailed_results(student_results, subjects, class_stats):
    """
    Display formatted results table.
    Demonstrates string formatting and conditional coloring.
    """
    print("\n" + "="*80)
    print(" " * 25 + "📊 DETAILED GRADE REPORT")
    print("="*80)
    
    # Display individual student results
    for result in student_results:
        color_code = get_grade_color(result['grade'])
        reset_code = '\033[0m'
        
        print(f"\n{'─'*80}")
        print(f"👤 STUDENT: {result['name']}")
        print(f"📈 AVERAGE: {result['average']:.1f}%")
        print(f"🎯 GRADE: {color_code}{result['grade']}{reset_code} {result['emoji']}")
        print(f"🏆 RANK: #{result['rank']}")
        print(f"💬 COMMENT: {result['comment']}")
        
        print("\nSubject-wise Performance:")
        print("─" * 40)
        for j, (subject, mark, grade) in enumerate(zip(subjects, result['marks'], result['subject_grades'])):
            sub_color = get_grade_color(grade)
            print(f"  {subject:<18}: {mark:>5.1f}%  {sub_color}{grade}{reset_code}")
    
    # Display class statistics
    print("\n" + "="*80)
    print(" " * 30 + "📈 CLASS STATISTICS")
    print("="*80)
    
    print(f"\n📋 Total Students: {class_stats['total_students']}")
    print(f"📊 Class Average: {class_stats['class_average']:.1f}%")
    print(f"⭐ Highest Average: {class_stats['highest_average']:.1f}% ({class_stats['highest_student']})")
    print(f"📉 Lowest Average: {class_stats['lowest_average']:.1f}% ({class_stats['lowest_student']})")
    
    print("\n📊 Grade Distribution:")
    for grade in ['A', 'B', 'C', 'D', 'F']:
        count = class_stats['grade_distribution'].get(grade, 0)
        percentage = (count / class_stats['total_students']) * 100
        bar = "█" * int(percentage / 5)
        color = get_grade_color(grade)
        print(f"  {color}{grade}{'\033[0m':<2}: {count:>2} students {bar} ({percentage:.1f}%)")

def display_summary_table(student_results, subjects):
    """Display compact summary table"""
    print("\n" + "="*100)
    print(f"{'SUMMARY TABLE':^100}")
    print("="*100)
    
    # Header
    header = f"{'Name':<20} | {'Average':>8} | {'Grade':^6} | {'Rank':^4} | "
    for subject in subjects[:3]:  # Show first 3 subjects
        header += f"{subject[:8]:>8} | "
    print(header)
    print("-"*100)
    
    # Data rows
    for result in student_results:
        color = get_grade_color(result['grade'])
        reset = '\033[0m'
        row = f"{result['name']:<20} | {result['average']:>8.1f} | "
        row += f"{color}{result['grade']:^6}{reset} | {result['rank']:^4} | "
        for mark in result['marks'][:3]:
            row += f"{mark:>8.1f} | "
        print(row)
    
    print("="*100)

# ============================================================================
# FILE OPERATIONS
# ============================================================================

def save_results_to_file(student_results, subjects, class_stats, filename="grade_results.txt"):
    """
    Save results to a text file.
    Demonstrates file I/O operations.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("="*60 + "\n")
            file.write(" " * 20 + "STUDENT GRADE REPORT\n")
            file.write("="*60 + "\n\n")
            
            file.write(f"Report Date: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write(f"Total Students: {class_stats['total_students']}\n")
            file.write(f"Class Average: {class_stats['class_average']:.1f}%\n\n")
            
            file.write("-"*60 + "\n")
            file.write("INDIVIDUAL STUDENT RESULTS\n")
            file.write("-"*60 + "\n\n")
            
            for result in student_results:
                file.write(f"Student: {result['name']}\n")
                file.write(f"Overall Average: {result['average']:.1f}%\n")
                file.write(f"Overall Grade: {result['grade']}\n")
                file.write(f"Rank: #{result['rank']}\n")
                file.write(f"Comment: {result['comment']}\n\n")
                
                file.write("Subject-wise Marks:\n")
                for subject, mark, grade in zip(subjects, result['marks'], result['subject_grades']):
                    file.write(f"  {subject:<18}: {mark:>5.1f}% ({grade})\n")
                file.write("\n" + "-"*40 + "\n\n")
            
            file.write("-"*60 + "\n")
            file.write("CLASS STATISTICS\n")
            file.write("-"*60 + "\n\n")
            
            file.write(f"Class Average: {class_stats['class_average']:.1f}%\n")
            file.write(f"Highest Average: {class_stats['highest_average']:.1f}% ({class_stats['highest_student']})\n")
            file.write(f"Lowest Average: {class_stats['lowest_average']:.1f}% ({class_stats['lowest_student']})\n\n")
            
            file.write("Grade Distribution:\n")
            for grade in ['A', 'B', 'C', 'D', 'F']:
                count = class_stats['grade_distribution'].get(grade, 0)
                percentage = (count / class_stats['total_students']) * 100
                file.write(f"  {grade}: {count} students ({percentage:.1f}%)\n")
        
        print(f"\n✅ Results saved to '{filename}'")
        return True
    except Exception as e:
        print(f"\n❌ Error saving file: {e}")
        return False

def search_student(student_results):
    """Search for a specific student by name"""
    print("\n" + "="*50)
    print("🔍 SEARCH STUDENT")
    print("="*50)
    
    search_name = input("Enter student name to search: ").strip().title()
    found = False
    
    for result in student_results:
        if search_name in result['name']:
            found = True
            color = get_grade_color(result['grade'])
            reset = '\033[0m'
            
            print(f"\n🎯 Found: {result['name']}")
            print(f"📈 Average: {result['average']:.1f}%")
            print(f"🎓 Grade: {color}{result['grade']}{reset} {result['emoji']}")
            print(f"🏆 Rank: #{result['rank']}")
            print(f"💬 Comment: {result['comment']}")
            print("-"*40)
    
    if not found:
        print(f"\n❌ No student found with name containing '{search_name}'")

# ============================================================================
# MENU SYSTEM
# ============================================================================

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print(" " * 15 + "📚 MENU OPTIONS")
    print("="*50)
    print("1. 📊 View Detailed Report")
    print("2. 📋 View Summary Table")
    print("3. 🔍 Search for a Student")
    print("4. 💾 Save Results to File")
    print("5. 🎯 Enter New Student Data")
    print("6. 🚪 Exit Program")
    print("="*50)

def main_menu(student_results, subjects, class_stats):
    """Handle menu interactions"""
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            display_detailed_results(student_results, subjects, class_stats)
        elif choice == '2':
            display_summary_table(student_results, subjects)
        elif choice == '3':
            search_student(student_results)
        elif choice == '4':
            filename = input("Enter filename (default: grade_results.txt): ").strip()
            if not filename:
                filename = "grade_results.txt"
            save_results_to_file(student_results, subjects, class_stats, filename)
        elif choice == '5':
            print("\n⚠️  Warning: This will clear current data. Continue? (y/n): ", end="")
            confirm = input().strip().lower()
            if confirm == 'y':
                return True  # Signal to restart data collection
        elif choice == '6':
            print("\n👋 Thank you for using the Grade Calculator!")
            return False
        else:
            print("❌ Invalid choice! Please enter 1-6")

# ============================================================================
# MAIN PROGRAM
# ============================================================================

def main():
    """
    Main function orchestrating the entire program flow.
    Demonstrates structured programming and control flow.
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("\n" + "="*60)
    print(" " * 18 + "🎓 STUDENT GRADE CALCULATOR")
    print(" " * 12 + "Week 2 Project - Control Flow & Data Structures")
    print("="*60)
    print("\nWelcome! This program will help you calculate and analyze")
    print("student grades with detailed statistics and reporting.\n")
    
    restart = True
    while restart:
        # Collect data
        student_names, student_marks, subjects = collect_student_data()
        
        # Calculate results
        student_results, class_stats = calculate_results(student_names, student_marks, subjects)
        
        # Show initial results
        display_summary_table(student_results, subjects)
        
        # Enter menu system
        restart = main_menu(student_results, subjects, class_stats)
        
        if restart:
            print("\n" + "="*50)
            print("Starting new session...")
            print("="*50)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program terminated by user. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        print("Please check your inputs and try again.")
