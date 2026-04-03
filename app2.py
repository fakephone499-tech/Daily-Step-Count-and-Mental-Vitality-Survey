import streamlit as st
import json
import csv
import re
from datetime import datetime

# ---------------- QUESTIONS ----------------
questions = [
    {
        "q": "How does walking affect your physical condition during the day?",
        "opts": [
            ("It greatly improves my energy and physical condition", 0),
            ("It slightly improves my condition", 1),
            ("It has no noticeable effect", 2),
            ("It sometimes makes me feel tired", 3),
            ("It makes me feel more physically exhausted", 4)
        ]
    },
    {
        "q": "After finishing your daily tasks, how do you feel about going for a walk?",
        "opts": [
            ("I feel motivated and energized to walk", 0),
            ("I am willing to walk with little effort", 1),
            ("I feel neutral about it", 2),
            ("I feel somewhat tired but may still walk", 3),
            ("I feel too tired and avoid walking", 4)
        ]
    },
    {
        "q": "To what extent do you believe walking helps reduce your stress?",
        "opts": [
            ("It reduces my stress significantly", 0),
            ("It helps reduce stress", 1),
            ("It has a small effect", 2),
            ("It rarely helps", 3),
            ("It does not help at all", 4)
        ]
    },
    {
        "q": "When going for a walk, how do you usually choose your location?",
        "opts": [
            ("I always choose calm or pleasant walking areas", 0),
            ("I often prefer comfortable locations", 1),
            ("I sometimes consider the location", 2),
            ("I rarely think about where I walk", 3),
            ("I do not consider location at all", 4)
        ]
    },
    {
        "q": "What is your opinion about walking as a daily activity?",
        "opts": [
            ("It is very valuable and beneficial", 0),
            ("It is useful", 1),
            ("It is neutral to me", 2),
            ("It feels slightly unnecessary", 3),
            ("It feels like a waste of time", 4)
        ]
    },
    {
        "q": "How regularly do you go for walks intentionally?",
        "opts": [
            ("Daily", 0),
            ("Several times a week", 1),
            ("Occasionally", 2),
            ("Rarely", 3),
            ("Never", 4)
        ]
    },
    {
        "q": "After walking, how do you usually feel mentally?",
        "opts": [
            ("Very refreshed", 0),
            ("Refreshed", 1),
            ("Neutral", 2),
            ("Slightly tired", 3),
            ("Mentally drained", 4)
        ]
    },
    {
        "q": "How often do you reach your personal daily step goal?",
        "opts": [
            ("Always", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4)
        ]
    },
    {
        "q": "How often do you consider participating in walking or fitness events (e.g., step challenges, marathon)?",
        "opts": [
            ("Very often", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4)
        ]
    },
    {
        "q": "How strongly do you agree that regular physical activity (e.g., walking, running) improves overall health?",
        "opts": [
            ("Strongly agree", 0),
            ("Agree", 1),
            ("Neutral", 2),
            ("Disagree", 3),
            ("Strongly disagree", 4)
        ]
    },
    {
        "q": "How would you rate your overall mental well-being?",
        "opts": [
            ("Excellent", 0),
            ("Good", 1),
            ("Average", 2),
            ("Poor", 3),
            ("Very poor", 4)
        ]
    },
    {
        "q": "How frequently do you feel calm and relaxed?",
        "opts": [
            ("Always", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4)
        ]
    },
    {
        "q": "How often do you experience difficulty concentrating?",
        "opts": [
            ("Never", 0),
            ("Rarely", 1),
            ("Sometimes", 2),
            ("Often", 3),
            ("Always", 4)
        ]
    },
    {
        "q": "How often do you track your daily step count or walking distance?",
        "opts": [
            ("Always", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4)
        ]
    },
    {
        "q": "When attempting longer walking distances, how often do you experience physical discomfort or minor injuries?",
        "opts": [
            ("Never", 0),
            ("Rarely", 1),
            ("Sometimes", 2),
            ("Often", 3),
            ("Always", 4)]},
]

# ---------------- RESULT ----------------
def interpret_score(score):
    if score <= 12:
        return "Excellent vitality"
    elif score <= 24:
        return "Good vitality"
    elif score <= 36:
        return "Moderate vitality"
    elif score <= 48:
        return "Low vitality"
    else:
        return "Very low vitality"

# ---------------- VALIDATION ----------------
def validate_name(name):
    return bool(re.fullmatch(r"[A-Za-z\s'\-]+", name))

def validate_dob(dob):
    try:
        datetime.strptime(dob, "%Y-%m-%d")
        return True
    except:
        return False

# ---------------- UI ----------------
st.title("🚶 Daily Step & Mental Vitality Survey")

mode = st.radio("Choose option:", ["Start New Survey", "Load File"])

# ---------------- LOAD FILE ----------------
if mode == "Load File":
    file = st.file_uploader("Upload file (json/csv/txt)")
    if file:
        st.write(file.read().decode("utf-8"))

# ---------------- NEW SURVEY ----------------
else:
    name = st.text_input("Given Name")
    surname = st.text_input("Surname")
    dob = st.text_input("DOB (YYYY-MM-DD)")
    sid = st.text_input("Student ID")

    if st.button("Start Survey"):
        if not validate_name(name):
            st.error("Invalid name")
        elif not validate_name(surname):
            st.error("Invalid surname")
        elif not validate_dob(dob):
            st.error("Invalid DOB")
        elif not sid.isdigit():
            st.error("Student ID must be digits")
        else:
            total = 0
            answers = []

            for i, q in enumerate(questions):
                choice = st.selectbox(f"Q{i+1}. {q['q']}", [o[0] for o in q["opts"]])
                score = next(s for t, s in q["opts"] if t == choice)
                total += score
                answers.append({"question": q["q"], "answer": choice, "score": score})

            result = interpret_score(total)

            st.success(f"Result: {result}")
            st.write(f"Score: {total}")

            data = {
                "name": name,
                "surname": surname,
                "dob": dob,
                "student_id": sid,
                "score": total,
                "result": result,
                "answers": answers
            }

            st.download_button("Download JSON", json.dumps(data, indent=2), "result.json")

            csv_data = "Question,Answer,Score\n"
            for a in answers:
                csv_data += f"{a['question']},{a['answer']},{a['score']}\n"

            st.download_button("Download CSV", csv_data, "result.csv")