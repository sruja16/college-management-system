from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Count
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import (
    Department,
    Course,
    Subject,
    Faculty,
    Student,
    Attendance,
    Examination,
    Result,
    Fee,
    Notice,
)

from .forms import (
    DepartmentForm,
    CourseForm,
    SubjectForm,
    FacultyForm,
    StudentForm,
    AttendanceForm,
    ExaminationForm,
    ResultForm,
    FeeForm,
    NoticeForm,
)

# ==========================
# Authentication
# ==========================

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")

        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("dashboard")

        else:

            messages.error(request, "Invalid Username or Password")

    return render(request, "login.html")


def logout_view(request):

    logout(request)

    return redirect("login")

# -------------------------
# Home Page
# -------------------------
def home(request):
    return render(request, "home.html")


# -------------------------
# Dashboard
# -------------------------
@login_required(login_url='login')
def dashboard(request):

    total_students = Student.objects.count()
    total_faculty = Faculty.objects.count()
    total_departments = Department.objects.count()
    total_courses = Course.objects.count()
    total_subjects = Subject.objects.count()
    total_exams = Examination.objects.count()
    total_notices = Notice.objects.count()

    context = {
        "total_students": total_students,
        "total_faculty": total_faculty,
        "total_departments": total_departments,
        "total_courses": total_courses,
        "total_subjects": total_subjects,
        "total_exams": total_exams,
        "total_notices": total_notices,
    }

    return render(request, "dashboard.html", context)

# =========================
# Department CRUD
# =========================

# View All Departments
@login_required(login_url='login')
def department_list(request):
    departments = Department.objects.all()
    return render(request, "departments/department_list.html", {
        "departments": departments
    })


# Add Department
def add_department(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department added successfully.")
            return redirect("department_list")
    else:
        form = DepartmentForm()

    return render(request, "departments/add_department.html", {
        "form": form
    })


# Edit Department
def edit_department(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("department_list")

    else:
        form = DepartmentForm(instance=department)

    return render(request, "departments/edit_department.html", {
        "form": form
    })


# Delete Department
def delete_department(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        department.delete()
        messages.success(request, "Department deleted successfully.")
        return redirect("department_list")

    return render(request, "departments/delete_department.html", {
        "department": department
    })

# =========================
# Course CRUD
# =========================

# View All Courses
@login_required(login_url='login')
def course_list(request):
    courses = Course.objects.all()
    return render(request, "courses/course_list.html", {
        "courses": courses
    })


# Add Course
def add_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully.")
            return redirect("course_list")

    else:
        form = CourseForm()

    return render(request, "courses/add_course.html", {
        "form": form
    })


# Edit Course
def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully.")
            return redirect("course_list")

    else:
        form = CourseForm(instance=course)

    return render(request, "courses/edit_course.html", {
        "form": form
    })


# Delete Course
def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully.")
        return redirect("course_list")

    return render(request, "courses/delete_course.html", {
        "course": course
    })

# =========================
# Subject CRUD
# =========================

# View All Subjects
@login_required(login_url='login')
def subject_list(request):
    subjects = Subject.objects.all()

    return render(request, "subjects/subject_list.html", {
        "subjects": subjects
    })


# Add Subject
def add_subject(request):

    if request.method == "POST":

        form = SubjectForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Subject added successfully.")
            return redirect("subject_list")

    else:
        form = SubjectForm()

    return render(request, "subjects/add_subject.html", {
        "form": form
    })


# Edit Subject
def edit_subject(request, pk):

    subject = get_object_or_404(Subject, pk=pk)

    if request.method == "POST":

        form = SubjectForm(request.POST, instance=subject)

        if form.is_valid():
            form.save()
            messages.success(request, "Subject updated successfully.")
            return redirect("subject_list")

    else:
        form = SubjectForm(instance=subject)

    return render(request, "subjects/edit_subject.html", {
        "form": form
    })


# Delete Subject
def delete_subject(request, pk):

    subject = get_object_or_404(Subject, pk=pk)

    if request.method == "POST":
        subject.delete()
        messages.success(request, "Subject deleted successfully.")
        return redirect("subject_list")

    return render(request, "subjects/delete_subject.html", {
        "subject": subject
    })

# =========================
# Faculty CRUD
# =========================

# View All Faculty
@login_required(login_url='login')
def faculty_list(request):
    faculty = Faculty.objects.all()

    return render(request, "faculty/faculty_list.html", {
        "faculty": faculty
    })


# Add Faculty
def add_faculty(request):

    if request.method == "POST":

        form = FacultyForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Faculty added successfully.")
            return redirect("faculty_list")

    else:
        form = FacultyForm()

    return render(request, "faculty/add_faculty.html", {
        "form": form
    })


# Edit Faculty
def edit_faculty(request, pk):

    faculty = get_object_or_404(Faculty, pk=pk)

    if request.method == "POST":

        form = FacultyForm(request.POST, instance=faculty)

        if form.is_valid():
            form.save()
            messages.success(request, "Faculty updated successfully.")
            return redirect("faculty_list")

    else:
        form = FacultyForm(instance=faculty)

    return render(request, "faculty/edit_faculty.html", {
        "form": form
    })


# Delete Faculty
def delete_faculty(request, pk):

    faculty = get_object_or_404(Faculty, pk=pk)

    if request.method == "POST":
        faculty.delete()
        messages.success(request, "Faculty deleted successfully.")
        return redirect("faculty_list")

    return render(request, "faculty/delete_faculty.html", {
        "faculty": faculty
    })

# =========================
# Student CRUD
# =========================

# View All Students
@login_required(login_url='login')
def student_list(request):
    students = Student.objects.all().order_by("usn")

    return render(request, "students/student_list.html", {
        "students": students
    })


# Add Student
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_list")

    else:
        form = StudentForm()

    return render(request, "students/add_student.html", {
        "form": form
    })


# View Student Details
def student_detail(request, pk):

    student = get_object_or_404(Student, pk=pk)

    return render(request, "students/student_detail.html", {
        "student": student
    })


# Edit Student
def edit_student(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("student_list")

    else:
        form = StudentForm(instance=student)

    return render(request, "students/edit_student.html", {
        "form": form,
        "student": student
    })


# Delete Student
def delete_student(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")

    return render(request, "students/delete_student.html", {
        "student": student
    })


# Search Students
def search_student(request):

    query = request.GET.get("q")

    if query:
        students = Student.objects.filter(
            first_name__icontains=query
        ) | Student.objects.filter(
            last_name__icontains=query
        ) | Student.objects.filter(
            usn__icontains=query
        )
    else:
        students = Student.objects.all()

    return render(request, "students/student_list.html", {
        "students": students
    })

# =========================
# Attendance CRUD
# =========================

# View All Attendance
@login_required(login_url='login')
def attendance_list(request):
    attendance = Attendance.objects.select_related(
        "student",
        "faculty",
        "subject"
    ).all().order_by("-date")

    return render(request, "attendance/attendance_list.html", {
        "attendance": attendance
    })


# Add Attendance
def add_attendance(request):

    if request.method == "POST":

        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Attendance added successfully.")
            return redirect("attendance_list")

    else:
        form = AttendanceForm()

    return render(request, "attendance/add_attendance.html", {
        "form": form
    })


# Edit Attendance
def edit_attendance(request, pk):

    attendance = get_object_or_404(
        Attendance,
        pk=pk
    )

    if request.method == "POST":

        form = AttendanceForm(
            request.POST,
            instance=attendance
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Attendance updated successfully.")
            return redirect("attendance_list")

    else:
        form = AttendanceForm(instance=attendance)

    return render(request, "attendance/edit_attendance.html", {
        "form": form
    })


# Delete Attendance
def delete_attendance(request, pk):

    attendance = get_object_or_404(
        Attendance,
        pk=pk
    )

    if request.method == "POST":
        attendance.delete()
        messages.success(request, "Attendance deleted successfully.")
        return redirect("attendance_list")

    return render(request, "attendance/delete_attendance.html", {
        "attendance": attendance
    })


# Student Attendance History
def student_attendance(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    attendance = Attendance.objects.filter(
        student=student
    ).order_by("-date")

    total = attendance.count()

    present = attendance.filter(
        status="Present"
    ).count()

    absent = attendance.filter(
        status="Absent"
    ).count()

    percentage = 0

    if total > 0:
        percentage = round((present / total) * 100, 2)

    context = {
        "student": student,
        "attendance": attendance,
        "total": total,
        "present": present,
        "absent": absent,
        "percentage": percentage,
    }

    return render(
        request,
        "attendance/student_attendance.html",
        context
    )

# =========================
# Examination CRUD
# =========================

# View All Examinations
@login_required(login_url='login')
def examination_list(request):
    examinations = Examination.objects.all().order_by("-exam_date")

    return render(request, "examinations/examination_list.html", {
        "examinations": examinations
    })


# Add Examination
def add_examination(request):

    if request.method == "POST":

        form = ExaminationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Examination added successfully.")
            return redirect("examination_list")

    else:
        form = ExaminationForm()

    return render(request, "examinations/add_examination.html", {
        "form": form
    })


# Edit Examination
def edit_examination(request, pk):

    examination = get_object_or_404(Examination, pk=pk)

    if request.method == "POST":

        form = ExaminationForm(
            request.POST,
            instance=examination
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Examination updated successfully.")
            return redirect("examination_list")

    else:
        form = ExaminationForm(instance=examination)

    return render(request, "examinations/edit_examination.html", {
        "form": form
    })


# Delete Examination
def delete_examination(request, pk):

    examination = get_object_or_404(Examination, pk=pk)

    if request.method == "POST":
        examination.delete()
        messages.success(request, "Examination deleted successfully.")
        return redirect("examination_list")

    return render(request, "examinations/delete_examination.html", {
        "examination": examination
    })


# =========================
# Result CRUD
# =========================

# View Results
@login_required(login_url='login')
def result_list(request):

    results = Result.objects.select_related(
        "student",
        "exam"
    ).all()

    return render(request, "results/result_list.html", {
        "results": results
    })


# Add Result
def add_result(request):

    if request.method == "POST":

        form = ResultForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Result added successfully.")
            return redirect("result_list")

    else:
        form = ResultForm()

    return render(request, "results/add_result.html", {
        "form": form
    })


# Edit Result
def edit_result(request, pk):

    result = get_object_or_404(Result, pk=pk)

    if request.method == "POST":

        form = ResultForm(
            request.POST,
            instance=result
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Result updated successfully.")
            return redirect("result_list")

    else:
        form = ResultForm(instance=result)

    return render(request, "results/edit_result.html", {
        "form": form
    })


# Delete Result
def delete_result(request, pk):

    result = get_object_or_404(Result, pk=pk)

    if request.method == "POST":
        result.delete()
        messages.success(request, "Result deleted successfully.")
        return redirect("result_list")

    return render(request, "results/delete_result.html", {
        "result": result
    })


# Student Result History
def student_results(request, student_id):

    student = get_object_or_404(Student, id=student_id)

    results = Result.objects.filter(
        student=student
    ).select_related("exam")

    return render(request, "results/student_results.html", {
        "student": student,
        "results": results
    })

# =========================
# Fee CRUD
# =========================
@login_required(login_url='login')
def fee_list(request):
    fees = Fee.objects.select_related("student").all()

    return render(request, "fees/fee_list.html", {
        "fees": fees
    })


def add_fee(request):

    if request.method == "POST":
        form = FeeForm(request.POST)

        if form.is_valid():
            fee = form.save(commit=False)
            fee.balance_fee = fee.total_fee - fee.paid_fee
            fee.save()

            messages.success(request, "Fee added successfully.")
            return redirect("fee_list")

    else:
        form = FeeForm()

    return render(request, "fees/add_fee.html", {
        "form": form
    })


def edit_fee(request, pk):

    fee = get_object_or_404(Fee, pk=pk)

    if request.method == "POST":

        form = FeeForm(request.POST, instance=fee)

        if form.is_valid():
            fee = form.save(commit=False)
            fee.balance_fee = fee.total_fee - fee.paid_fee
            fee.save()

            messages.success(request, "Fee updated successfully.")
            return redirect("fee_list")

    else:
        form = FeeForm(instance=fee)

    return render(request, "fees/edit_fee.html", {
        "form": form
    })


def delete_fee(request, pk):

    fee = get_object_or_404(Fee, pk=pk)

    if request.method == "POST":
        fee.delete()
        messages.success(request, "Fee deleted successfully.")
        return redirect("fee_list")

    return render(request, "fees/delete_fee.html", {
        "fee": fee
    })


# =========================
# Notice CRUD
# =========================
@login_required(login_url='login')
def notice_list(request):

    notices = Notice.objects.all().order_by("-created_at")

    return render(request, "notices/notice_list.html", {
        "notices": notices
    })


def add_notice(request):

    if request.method == "POST":

        form = NoticeForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Notice added successfully.")
            return redirect("notice_list")

    else:
        form = NoticeForm()

    return render(request, "notices/add_notice.html", {
        "form": form
    })


def edit_notice(request, pk):

    notice = get_object_or_404(Notice, pk=pk)

    if request.method == "POST":

        form = NoticeForm(request.POST, instance=notice)

        if form.is_valid():
            form.save()
            messages.success(request, "Notice updated successfully.")
            return redirect("notice_list")

    else:
        form = NoticeForm(instance=notice)

    return render(request, "notices/edit_notice.html", {
        "form": form
    })


def delete_notice(request, pk):

    notice = get_object_or_404(Notice, pk=pk)

    if request.method == "POST":
        notice.delete()
        messages.success(request, "Notice deleted successfully.")
        return redirect("notice_list")

    return render(request, "notices/delete_notice.html", {
        "notice": notice
    })

def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, "Login Successful")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')