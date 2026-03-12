from skill_database import SKILL_DATABASE

def calculate_score(tokens):
    total_skills = 0
    matched_skills = 0

    for category in SKILL_DATABASE:
        for skill in SKILL_DATABASE[category]:
            total_skills += 1
            if skill in tokens:
                matched_skills += 1

    percentage = (matched_skills / total_skills) * 100
    return percentage, matched_skills, total_skills