
# Experiment 12: AI-Assisted Generation of
# Technical Content and Python Programs

import pandas as pd
from pathlib import Path

# Create technical task dataset
data = {
    "Task_ID": ["G101", "G102", "G103", "G104", "G105"],

    "Topic": [
        "CSV Data Analysis",
        "Temperature Conversion",
        "Password Validation",
        "List Statistics",
        "Text Analysis"
    ],

    "Audience": [
        "Beginner Python student",
        "Beginner Python student",
        "Intermediate Python student",
        "Beginner Python student",
        "Beginner Python student"
    ],

    "Task_Description": [
        "Calculate average numeric values in a CSV column.",
        "Convert Celsius to Fahrenheit.",
        "Generate a password-strength checker.",
        "Find minimum, maximum and range.",
        "Count total and unique words."
    ],

    "Requirements": [
        "Validate column, ignore missing values and round average to two decimals.",
        "Accept numeric input and use F = (C * 9/5) + 32.",
        "Check length, uppercase, lowercase, digit and special character.",
        "Reject an empty list and return three statistics.",
        "Normalize case and remove punctuation before counting."
    ]
}

df = pd.DataFrame(data)


# Python program templates
templates = {

    "CSV Data Analysis": '''
import pandas as pd

def column_average(filename, column):

    data = pd.read_csv(filename)

    if column not in data.columns:
        raise ValueError("Column not found")

    values = pd.to_numeric(
        data[column],
        errors="coerce"
    ).dropna()

    if values.empty:
        raise ValueError("No numeric values available")

    return round(values.mean(), 2)


# Example
# print(column_average("data.csv", "Marks"))
''',

    "Temperature Conversion": '''
def celsius_to_fahrenheit(celsius):

    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be numeric")

    return round((celsius * 9 / 5) + 32, 2)


# Example
print("Fahrenheit:", celsius_to_fahrenheit(25))
''',

    "Password Validation": '''
def check_password(password):

    checks = {
        "Minimum 8 characters": len(password) >= 8,

        "Uppercase": any(c.isupper() for c in password),

        "Lowercase": any(c.islower() for c in password),

        "Digit": any(c.isdigit() for c in password),

        "Special character": any(
            not c.isalnum() for c in password
        )
    }

    for rule, passed in checks.items():

        print(
            rule,
            ":",
            "Pass" if passed else "Fail"
        )

    return all(checks.values())


# Example
print(check_password("Example@123"))
''',

    "List Statistics": '''
def list_statistics(values):

    if not values:
        raise ValueError("List cannot be empty")

    return {
        "minimum": min(values),
        "maximum": max(values),
        "range": max(values) - min(values)
    }


# Example
numbers = [10, 20, 30, 40, 50]

print(list_statistics(numbers))
''',

    "Text Analysis": '''
import string

def analyze_text(text):

    cleaned = text.translate(
        str.maketrans("", "", string.punctuation)
    ).lower()

    words = cleaned.split()

    return {
        "total_words": len(words),
        "unique_words": len(set(words))
    }


# Example
sentence = "Python is easy and Python is useful."

print(analyze_text(sentence))
'''
}


# Create output directory
output_dir = Path("generated_technical_content")

output_dir.mkdir(exist_ok=True)


# Generate technical content and programs
print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")

for _, row in df.iterrows():

    topic = row["Topic"]

    code = templates[topic]

    explanation = (
        f"Topic: {topic}\n"
        f"Audience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
        "Approach: validate inputs, process data "
        "and present a clear result."
    )

    file_stem = row["Task_ID"].lower()

    # Save Python program
    (output_dir / f"{file_stem}.py").write_text(
        code,
        encoding="utf-8"
    )

    # Save technical explanation
    (output_dir / f"{file_stem}_notes.txt").write_text(
        explanation,
        encoding="utf-8"
    )

    print("\nTask ID:", row["Task_ID"])

    print("Topic:", topic)

    print(explanation)

    print(
        "Saved:",
        f"{file_stem}.py",
        "and",
        f"{file_stem}_notes.txt"
    )


# Display total generated files
print(
    "\nTotal generated files:",
    len(list(output_dir.iterdir()))
)

print("\nTemplate-based generation completed.")

print("No external LLM is called.")
