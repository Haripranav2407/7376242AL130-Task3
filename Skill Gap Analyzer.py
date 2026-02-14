required_skills = {"Python", "DSA", "SQL", "Machine Learning"}
student_skills = {"Python", "SQL", "HTML"}
missing_skills = required_skills - student_skills
extra_skills = student_skills - required_skills
print("Missing skills:", missing_skills)
print("Extra skills:", extra_skills)