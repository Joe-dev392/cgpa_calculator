
def calc_gpa():
    count = 0
    semester_total_credit_unit = 0
    semester_total_weighted_grade_point = 0
    semester = int(input('Input number of Semesters you want to check: '))
    while count != semester:
        count += 1
        print('In Semester ',count)
        print("Input Number of Courses: ")
        number_of_classes = int(input())
        number = 0
        wgp = 0
        total_credit = 0
        for number in range(number, number_of_classes):
            print("Input score for course ", number + 1)
            score = int(input())
            print("Input Credit Unit for course: ", number + 1)
            credit_unit = int(input())
            if score >= 70 and score <= 100:
                grade = 5
                wgp += credit_unit * grade
                total_credit += credit_unit
            elif score >= 60 and score <= 69:
                grade = 4
                wgp += credit_unit * grade
                total_credit += credit_unit
            elif score >= 50 and score <= 59:
                grade = 3
                wgp += credit_unit * grade
                total_credit += credit_unit
            elif score >= 45 and score <= 49:
                grade = 2
                wgp += credit_unit * grade
                total_credit += credit_unit
            elif score >= 40 and score <= 44:
                grade = 1
                wgp += credit_unit * grade
                total_credit += credit_unit
            elif score >= 0 and score <= 39:
                grade = 0
                wgp += credit_unit * grade
                total_credit += credit_unit
            else:
                print("ERROR!!!!")
        semester_total_weighted_grade_point += wgp
        semester_total_credit_unit += total_credit
    cgpa = semester_total_weighted_grade_point / semester_total_credit_unit

    if cgpa >= 4.5:
        print("Congratulations your cGpa is " + str(cgpa) + " You are a first Class Student")
    elif cgpa >= 3.5 and cgpa <= 4.44:
        print("Congratulations your cGpa is " + str(cgpa) + " You are a second class upper student")
    elif cgpa >= 2.5 and cgpa <= 3.49:
        print("Congratulations your cGpa is " + str(cgpa) + " You are a second class lower student")
    elif cgpa >= 1.5 and cgpa <= 2.49:
        print("Congratulations your cGpa is " + str(cgpa) + " You are a Third class student")
    elif cgpa >= 0 and cgpa <= 1.49:
        print("Sorry your cGpa is " + str(cgpa) + " You Failed")
calc_gpa()






