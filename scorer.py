from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(jd,resume):

    docs=[jd,resume]

    vectorizer=TfidfVectorizer(stop_words="english")

    matrix=vectorizer.fit_transform(docs)

    score=cosine_similarity(matrix[0:1],matrix[1:])[0][0]

    return score


def final_score(skill_match,total_skills,experience,education,similarity):
    if total_skills == 0:
        total_skills = 1

    skill_score=(skill_match/total_skills)*40

    exp_score=min(experience,2)/2*30

    edu_score=20 if education!="Not Found" else 0

    similarity_score=similarity*10

    total=skill_score+exp_score+edu_score+similarity_score

    return round(total,2)