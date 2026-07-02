number_of_students = int(input("How many students?: "))

averages = []

for student_number in range(number_of_students):
    student = input("Student: ")
    physics = float(input("Physical Science: "))
    maths = float(input("Mathematics: "))
    egd = float(input("Engineerng, Graphics and Design: "))
    xhosa = float(input("IsiXhosa Home Language: "))
    english = float(input("English First Additional Language: "))
    lo = float(input("Life Orienation: "))
    electronics = float(input("Electrical Technology (Electronics): "))
    
    average = (physics + maths + egd + xhosa + english + lo + electronics) / 7
    rounded_average = round(average, 2)
    print("===============================")
    print("STUDENT MARKS")
    print("===============================")
    print("Student: ", student)
    print("Physical Science: ", physics)
    print("Mathematics: ", maths)
    print("Engineering, Graphics and Design: ", egd)
    print("IsiXhosa Home Language: ", xhosa)
    print("English First Additional Language: ", english)
    print("Life Orienation: ", lo)
    print("Electrical Technology (Electronics): ", electronics)
    print("Average: ", rounded_average)
    
    averages.append(rounded_average)
    
    if rounded_average < 50.00:
        print("Fail")
    elif rounded_average >= 80:
        print("Pass with Distinction")
    else:
        print("Pass")
        
print("Highest Average: ", max(averages))
print("Lowest Average: ", min(averages))
print("Students Entered: ", student_number)
