
# Experiment 10: Prompt Design and Evaluation Using Generative AI

import pandas as pd

# Create prompt evaluation dataset
data = {
    "Prompt_ID": ["P101", "P102", "P103", "P104", "P105"],

    "Task": [
        "Explain photosynthesis",
        "Write a formal email",
        "Python debugging",
        "Summarize a report",
        "Compare algorithms"
    ],

    "Weak_Prompt": [
        "Explain this",
        "Write email",
        "Fix code",
        "Summarize",
        "Compare"
    ],

    "Improved_Prompt": [
        "Act as a science teacher. Explain photosynthesis for a student in under 100 words using bullet points and an example.",
        "You are a manager. Draft a formal college email in under 100 words with a suitable subject.",
        "Act as a Python expert. Review this project code, explain the error and provide corrected code in bullet points.",
        "You are a report writer. Summarize the project report in five bullet points with examples.",
        "Act as a computer science teacher. Compare sorting algorithms in a table with examples."
    ]
}

df = pd.DataFrame(data)

# Function to evaluate prompts
def evaluate_prompt(prompt):

    text = prompt.lower()

    features = {
        "Role": any(word in text for word in ["act as", "you are"]),

        "Context": any(word in text for word in [
            "student", "manager", "college",
            "project", "report"
        ]),

        "Clear task": any(word in text for word in [
            "explain", "draft", "review",
            "summarize", "compare"
        ]),

        "Constraints": any(word in text for word in [
            "words", "bullet", "under",
            "three", "five"
        ]),

        "Output format": any(word in text for word in [
            "table", "subject",
            "bullet points", "example"
        ])
    }

    return sum(features.values()), features


# Evaluate each prompt
print("----- PROMPT DESIGN AND EVALUATION -----")

for _, row in df.iterrows():

    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])

    improved_score, features = evaluate_prompt(
        row["Improved_Prompt"]
    )

    print("\nPrompt ID:", row["Prompt_ID"])
    print("Task:", row["Task"])

    print("Weak prompt score:", weak_score, "/5")

    print("Improved prompt score:", improved_score, "/5")

    print(
        "Satisfied features:",
        ", ".join(
            k for k, v in features.items() if v
        )
    )

    if improved_score > weak_score:
        print("Evaluation: Improved")
    else:
        print("Evaluation: Needs review")


# Calculate average scores
df["Weak_Score"] = df["Weak_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

df["Improved_Score"] = df["Improved_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

print("\n----- OVERALL SUMMARY -----")

print(
    "Average weak prompt score:",
    round(df["Weak_Score"].mean(), 2)
)

print(
    "Average improved prompt score:",
    round(df["Improved_Score"].mean(), 2)
)

print("\nEvaluation completed successfully!")

print(
    "Note: This is a rule-based prompt-quality checklist, "
    "not a live LLM evaluation."
)
