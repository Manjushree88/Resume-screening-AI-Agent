import os

from parser import (
    extract_text,
    extract_skills,
    extract_education,
    extract_experience
)

from scorer import (
    calculate_similarity,
    final_score
)

from utils import save_results


# ------------------------------
# Load Job Description
# ------------------------------

jd_path = "jd/job_description.txt"

if not os.path.exists(jd_path):
    print("Job Description not found!")
    exit()

with open(jd_path, "r", encoding="utf-8") as f:
    job_description = f.read()


# ------------------------------
# Read Resumes
# ------------------------------

resume_folder = "resumes"

if not os.path.exists(resume_folder):
    print("Resumes folder not found!")
    exit()

resume_files = []
resume_texts = []

for file in os.listdir(resume_folder):

    path = os.path.join(resume_folder, file)

    if file.endswith((".pdf", ".docx", ".txt")):

        text = extract_text(path)

        resume_files.append(file)
        resume_texts.append(text)


# ------------------------------
# Calculate Scores
# ------------------------------

results = []

for file, resume in zip(resume_files, resume_texts):

    similarity = calculate_similarity(job_description, resume)

    skills = extract_skills(resume)

    education = extract_education(resume)

    experience = extract_experience(resume)

    matched_skills = []

    for skill in skills:

        if skill.lower() in job_description.lower():

            matched_skills.append(skill)

    score = final_score(
        len(matched_skills),
        len(skills) if len(skills) > 0 else 1,
        experience,
        education,
        similarity
    )

    results.append({

        "Candidate": file,

        "Score": score,

        "Skills": matched_skills,

        "Experience": experience,

        "Education": education,

        "Reason": "Matched using TF-IDF, Skills, Education and Experience"

    })


# ------------------------------
# Sort Results
# ------------------------------

results = sorted(results, key=lambda x: x["Score"], reverse=True)


# ------------------------------
# Display Results
# ------------------------------

print("=" * 60)
print("Resume Screening Results")
print("=" * 60)

for r in results:

    print()

    print("Candidate :", r["Candidate"])

    print("Score :", r["Score"])

    print("Skills :", ", ".join(r["Skills"]) if r["Skills"] else "No Matching Skills")

    print("Experience :", r["Experience"], "Years")

    print("Education :", r["Education"])

    print("Reason :", r["Reason"])

    print("-" * 60)


# ------------------------------
# Save Output
# ------------------------------

save_results(results)

print("\nResults saved successfully!")