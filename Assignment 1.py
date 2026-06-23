# All students in the class
all_students = {"Jane","Chad","Ezinne","Mekus","Praise","Joy","Prosper","Unachukwu","Chinyere","Chikky","Khriss"}

#  Days of Attendance
monday = {"Jane", "Ezinne", "Praise", "Prosper", "Chinyere", "Khriss"}
tuesday = {"Chad", "Mekus", "Joy", "Unachukwu", "Chikky", "Chinyere"}
wednesday = {"Ezinne", "Joy", "Chinyere", "Jane", "Mekus"}

# Students who attended all 3 days
all_three_days = monday & tuesday & wednesday

# Students who attended at least one day
attended_anyday = monday | tuesday | wednesday

# Students who missed at least one day
missed_at_least_one = attended_anyday - all_three_days

# Students who never attended
never_attended = all_students - attended_anyday

# Students who attended only once
only_once = set()

for student in all_students:
    count = 0

    if student in monday:
        count += 1
    if student in tuesday:
        count += 1
    if student in wednesday:
        count += 1

    if count == 1:
        only_once.add(student)

# Display results
print("Students who attended all 3 days:")
print(all_three_days)

print("Students who missed at least one day:")
print(missed_at_least_one)

print("Students who attended only once:")
print(only_once)

print("Students who never attended:")
print(never_attended)