
# Experiment 13: AI-Powered Study Assistant
# Using Python and Generative AI

import pandas as pd
import re

# Create study materials dataset
data = {
    "Topic": [
        "Python Programming",
        "Python Programming",
        "Artificial Intelligence",
        "Artificial Intelligence",
        "Data Science",
        "Data Science"
    ],

    "Concept": [
        "Functions",
        "Lists",
        "Machine Learning",
        "Neural Networks",
        "Data Cleaning",
        "Data Visualization"
    ],

    "Explanation": [
        "Functions are reusable blocks of code that perform specific tasks.",
        "Lists are ordered collections used to store multiple items in Python.",
        "Machine Learning enables computers to learn patterns from data.",
        "A neural network is a computational model inspired by connected neurons. It contains layers of nodes that learn patterns through training.",
        "Data cleaning is the process of identifying and correcting missing or incorrect data.",
        "Data visualization represents information using charts and graphs."
    ],

    "Keywords": [
        "function def reusable code",
        "list array collection items",
        "machine learning data patterns model",
        "neural networks nodes neurons layers",
        "data cleaning missing values errors",
        "visualization charts graphs matplotlib"
    ],

    "Quiz_Question": [
        "What is a function in Python?",
        "What is a list in Python?",
        "What is machine learning?",
        "What are the basic units in a neural network commonly called?",
        "What is data cleaning?",
        "What is data visualization?"
    ],

    "Difficulty": [
        "Easy",
        "Easy",
        "Medium",
        "Medium",
        "Easy",
        "Medium"
    ],

    "Answer": [
        "A reusable block of code.",
        "An ordered collection of items.",
        "Learning patterns from data.",
        "Nodes or neurons.",
        "Identifying and correcting incorrect data.",
        "Representing information using charts and graphs."
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save dataset as CSV
df.to_csv("experiment_13_study_materials.csv", index=False)

# Read CSV file
df = pd.read_csv("experiment_13_study_materials.csv")


# Tokenizer function
def tokenize(text):

    return set(
        re.findall(r"[a-zA-Z]+", str(text).lower())
    )


# Retrieve relevant study material
def retrieve_material(query):

    query_words = tokenize(query)

    scores = []

    for _, row in df.iterrows():

        searchable_text = " ".join([
            row["Topic"],
            row["Concept"],
            row["Explanation"],
            row["Keywords"]
        ])

        material_words = tokenize(searchable_text)

        score = (
            len(query_words & material_words)
            / max(len(query_words), 1)
        )

        scores.append(score)

    best_index = scores.index(max(scores))

    if scores[best_index] == 0:

        return None, 0

    return df.iloc[best_index], scores[best_index]


# Study assistant function
def study_assistant(query):

    material, score = retrieve_material(query)

    if material is None:

        print("No matching material found.")
        print("Try another concept.")

        return

    print("\n----- PERSONALIZED STUDY NOTES -----")

    print("Topic       :", material["Topic"])

    print("Concept     :", material["Concept"])

    print("Explanation :", material["Explanation"])

    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")

    print("Question    :", material["Quiz_Question"])

    print("Difficulty  :", material["Difficulty"])

    print("Answer      :", material["Answer"])


# Display available concepts
print(
    "Available concepts:",
    ", ".join(df["Concept"].tolist())
)

# Get user input
query = input("\nEnter a topic or concept to study: ")

# Run study assistant
study_assistant(query)

print("\nStudy assistant session completed.")

print(
    "Note: Matching is based on CSV keyword overlap, "
    "not a live Generative AI model."
)
