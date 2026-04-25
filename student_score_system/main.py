import csv

def read_student_information(file_path):
    data=[]
    with open(file_path, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

def write_student_information(file_path, data,fieldnames):
    with open(file_path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


from analysis import get_all_average, rank_student, filter_failed

def main():
    data = read_student_information('student_information.csv')
    data = get_all_average(data)
    ranked = rank_student(data)
    failed = filter_failed(data)

    fieldnames = ['name', 'math', 'python', 'english', 'average']
    write_student_information('ranked_students.csv', ranked, fieldnames)

    print("===排名结果===")
    for i,s in enumerate(ranked,1):
        print(f"{i},{s['name']},平均分: {s['average']}")

    print("\n===不及格学生===")
    for s in failed:
        print(f"{s['name']},数学: {s['math']},Python: {s['python']},英语: {s['english']}")  
    
if __name__ == "__main__":
    main()