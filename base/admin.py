from django.contrib import admin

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


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description")
    search_fields = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "department", "duration")
    list_filter = ("department",)
    search_fields = ("name",)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("id", "subject_code", "name", "course")
    list_filter = ("course",)
    search_fields = ("name", "subject_code")


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = (
        "faculty_id",
        "first_name",
        "last_name",
        "department",
        "email",
        "phone",
    )
    list_filter = ("department",)
    search_fields = (
        "faculty_id",
        "first_name",
        "last_name",
        "email",
    )


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "usn",
        "first_name",
        "last_name",
        "department",
        "course",
        "email",
        "phone",
    )
    list_filter = ("department", "course")
    search_fields = (
        "usn",
        "first_name",
        "last_name",
        "email",
    )


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "subject",
        "faculty",
        "date",
        "status",
    )
    list_filter = (
        "status",
        "date",
        "subject",
    )
    search_fields = ("student__usn",)


@admin.register(Examination)
class ExaminationAdmin(admin.ModelAdmin):
    list_display = (
        "exam_name",
        "subject",
        "exam_date",
        "total_marks",
    )
    list_filter = ("exam_date", "subject")
    search_fields = ("exam_name",)


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "exam",
        "marks_obtained",
    )
    list_filter = ("exam",)
    search_fields = ("student__usn",)


@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "total_fee",
        "paid_fee",
        "balance_fee",
        "payment_date",
    )
    list_filter = ("payment_date",)
    search_fields = ("student__usn",)


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "created_at",
    )
    search_fields = ("title",)