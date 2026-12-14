students = ['Ram', 'Sita', 'Shyam', 'Hari']
scores = [45, 82, 67, 38]

result = {name : 'Pass' for name, score in zip(students, scores) if score >= 50}

print(result)