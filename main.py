student_data = {
    "id1" : {"name": "Sara", "class": "v", "subject_itegration":
             "english, math , science"},
    "id2" : {"name": "John", "class": "v", "subject_itegration":
             "english, maths, scince"},
    "id3": {"name": "sara", "class": "v", "subject_itegration": "english, math , science"},
    "id4": {"name": "surya", "class": "v", "subject_itegration":"english, math , science"},         
}
result = {}
seen_keys = []
for student_id, details in student_data.items():
    unique_key = (details["name"], details["class"], details["subject_itegration"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details
for k, v in result.items():
    print(k, ":" ,v)
