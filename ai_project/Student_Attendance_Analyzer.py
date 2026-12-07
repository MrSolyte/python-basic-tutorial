
import numpy as np

#Attendance records for four students
        # 1 = Present, 0 = Absent

attendance = np.array([
    [1, 1, 1, 1, 1],
    [1, 0, 1, 1, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 1, 1, 0]
])

# Calculate attendance       for each student
attendance_count = np.sum(attendance, axis=1)

#Calculate       attendance percentage
attendance_percentage = (attendance_count / 5) * 100

#               Identify students with at least 80% attendance
eligible_students = np.where(attendance_percentage >= 80)[0] + 1

#calculate overall attendance percentage
overall_attendance = np.mean(attendance) * 100

            #Display report
print("Attendance Records:")
print(attendance)

print("\nAttendance Count:", attendance_count)
print("Attendance Percentage:", attendance_percentage)

print("Students with 80% or more attendance:", eligible_students)
print("Overall Attendance:", round(overall_attendance, 2), "%")
