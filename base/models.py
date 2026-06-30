from django.db import models


# -----------------------------
# Department
# -----------------------------
class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# -----------------------------
# Course
# -----------------------------
class Course(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# -----------------------------
# Subject
# -----------------------------
class Subject(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


# -----------------------------
# Faculty
# -----------------------------
class Faculty(models.Model):
    faculty_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    qualification = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# -----------------------------
# Student
# -----------------------------
class Student(models.Model):
    usn = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    dob = models.DateField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    admission_date = models.DateField()

    def __str__(self):
        return self.usn


# -----------------------------
# Attendance
# -----------------------------
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)

    date = models.DateField()

    STATUS = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    status = models.CharField(max_length=10, choices=STATUS)

    def __str__(self):
        return f"{self.student.usn} - {self.date}"


# -----------------------------
# Examination
# -----------------------------
class Examination(models.Model):
    exam_name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam_date = models.DateField()
    total_marks = models.IntegerField(default=100)

    def __str__(self):
        return self.exam_name


# -----------------------------
# Result
# -----------------------------
class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Examination, on_delete=models.CASCADE)

    marks_obtained = models.IntegerField()

    def __str__(self):
        return f"{self.student.usn} - {self.exam.exam_name}"


# -----------------------------
# Fee
# -----------------------------
class Fee(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    total_fee = models.DecimalField(max_digits=10, decimal_places=2)
    paid_fee = models.DecimalField(max_digits=10, decimal_places=2)
    balance_fee = models.DecimalField(max_digits=10, decimal_places=2)

    payment_date = models.DateField()

    def __str__(self):
        return self.student.usn


# -----------------------------
# Notice
# -----------------------------
class Notice(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title