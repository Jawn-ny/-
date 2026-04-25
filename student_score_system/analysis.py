def calc_average(scores):
    total = sum(scores)
    average = total / len(scores)
    return average

def get_all_average(data):
    for student in data:
        scores = [int(student['math']), int(student['python']), int(student['english'])]
        student['average'] = round(calc_average(scores), 2)
    return data

def rank_student(data):
    return sorted(data, key=lambda x: x['average'], reverse=True)

def filter_failed(data):
    failed = []
    for student in data:
        scores = [int(student['math']), int(student['python']), int(student['english'])]
        if any(score < 60 for score in scores):
            failed.append(student)
    return failed
