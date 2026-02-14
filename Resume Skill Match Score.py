required_skills = {
    "Python": 0.4,
    "DSA": 0.3,
    "SQL": 0.2,
    "ML": 0.1
}
candidate_skills = {
    "Python": 8,
    "DSA": 7,
    "HTML": 6,
    "SQL": 9
}
score = 0
for skill, weight in required_skills.items():
    if skill in candidate_skills:
        score += weight * candidate_skills[skill]
print("Match score:", score)