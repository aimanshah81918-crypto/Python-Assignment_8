'''#student profile system
student={
    "name":"Ameena shah",
    "age":16,
    "city":"karachi",
    "hobbies":["Reading","Cooking","Gaming"],
    "skills":["Python","Javascript","Css"],
   "marks":{
        "maths":70,
        "english":80,
        "science":87,
        "computer":79
    },
}

print(student["name"])
print(student["hobbies"][0])
print(len("skill"))
total_marks=student["marks"]["english"]+student["marks"]["maths"]+student["marks"]["science"]+student["marks"]["computer"]
print(total_marks)
average=total_marks/4
print(average)


if average >= 80:
    print("grade: A")
    print("Status: Passed")
elif average >= 70:
    print("grade: B")
    print("Status: Passed")
elif average >= 60:
    print("grade: C")
    print("Status: Passed")
else:
    print("grade:Fail")'''
'''
#question no 4
attendance = {
    "total_classes": 100,
    "attended_classes": 80,
    "fee":{
        "fee_paid":"True"
    },
    "skills":{
        "my skills":["Python","HTML","CSS"]
}

}
attendance_percentage = (attendance["attended_classes"] / attendance["total_classes"]) * 100
print(attendance_percentage)

if attendance_percentage < 75:
    print("Short Attendance")
else:
    print("Eligible For Exam")


if "fee_paid":
    print("fee cleared")
else:
    print("pending")

attendance["skills"]["my skills"].append("JavaScript")
print(attendance)
attendance["skills"]["my skills"].pop(1)
print(attendance)
print("ubdated list",attendance["skills"])
print(len(attendance["skills"]["my skills"]))'''

'''#question no 7 & 8
#Address Management System & Address Management System 
student = {
    "login": {
        "username": "Ameena shah",
        "password": "12345"
    },

    "address": {
        "area": "Orangi Town",
        "street": "Street 10",
        "house_number": "A-25"
    }
}

username = input("Enter Username: ")
password = input("Enter Password: ")

if username == student["login"]["username"] and password == student["login"]["password"]:
    print("Login Successful")
else:
    print("Invalid Credentials")

print(student["address"])
student["address"]["area"] = "North Karachi"
print(student["address"])
student["address"]["zip_code"] = "75850"
print(student["address"])'''


'''#question no 9
#Multiple Students Database
students = {
    "student1": {
        "name": "Ameena Shah",
        "city": "Karachi",
        "marks": 90
    },

    "student2": {
        "name": "Warishah",
        "city": "Lahore",
        "marks": 85
    }
}

print(students["student1"]["name"])
print(students["student2"]["marks"])
students["student1"]["city"] = "Islamabad"
print(students["student1"])'''


#question no 10
# Final Student Report Card System
student={
    "profile":{
        "name":"Ameena shah",
        "age":17,
        "city":"karachi",
    
    },
    "marks":{
        "maths":70,
        "english":80,
        "science":87,
        "computer":79
    },
     "attendance": {
        "total_classes": 100,
        "attended_classes": 80
    },

    "fee": {
        "fee_paid": True
    },

    "skills": ["Python", "Html", "CSS"],

    "address": {
        "area": "Orangi towm",
        "street": "Street 10",
        "house_number": "A-25",
        "zip_code": "75850"
    }
}

print("===== STUDENT REPORT CARD =====")
print("Name:", student["profile"]["name"])
print("Age:", student["profile"]["age"])
print("City:", student["profile"]["city"])
total = (
    student["marks"]["maths"] +
    student["marks"]["english"] +
    student["marks"]["science"] +
    student["marks"]["computer"]
)
percentage = total / 4
print("=====Conditions=====")
percentage=80
if percentage >= 80:
    print("grade A")
elif percentage >= 70:
    (print)("grade B")
elif percentage >= 60:
    print("grade C")
else:
    grade = "Fail"
print("=====Nested Dictionaries=====")
students = {
    "student1": {
        "name": "Ameena Shah",
        "city": "Karachi",
        "marks": 90
    },

    "student2": {
        "name": "Warishah",
        "city": "Lahore",
        "marks": 85
    }
}
print(students["student1"]["name"])
print(students["student2"]["marks"])
students["student1"]["city"] = "Islamabad"
print(students["student1"])

print("=====List=====")
student = {
    "name": "Aiman",
    "age": 16,
    "skills": ["Python", "HTML", "CSS"]
}
print(student["skills"][1])
print("=====Operators=====")
student={
    "marks":{
         "maths":70,
        "english":80,
        "science":87,
        "computer":79
    }
}
total_marks=student["marks"]["english"]+student["marks"]["maths"]+student["marks"]["science"]+student["marks"]["computer"]
print(total_marks)
average=total_marks/4
print(average)


("======User input======")
student = {
    "login": {
        "username": "Ameena shah",
        "password": "12345"
    },
}
username = input("Enter Username: ")
password = input("Enter Password: ")

if username == student["login"]["username"] and password == student["login"]["password"]:
    print("Login Successful")
else:
    print("Invalid Credentials")

print("======================") 