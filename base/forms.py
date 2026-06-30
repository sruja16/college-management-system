from django import forms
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


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = "__all__"


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = "__all__"


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = "__all__"


class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = "__all__"
        widgets = {
            "gender": forms.Select(
                choices=[
                    ("Male", "Male"),
                    ("Female", "Female"),
                    ("Other", "Other"),
                ]
            ),
        }


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"
        widgets = {
            "dob": forms.DateInput(attrs={"type": "date"}),
            "admission_date": forms.DateInput(attrs={"type": "date"}),
            "gender": forms.Select(
                choices=[
                    ("Male", "Male"),
                    ("Female", "Female"),
                    ("Other", "Other"),
                ]
            ),
        }


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = "__all__"
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }


class ExaminationForm(forms.ModelForm):
    class Meta:
        model = Examination
        fields = "__all__"
        widgets = {
            "exam_date": forms.DateInput(attrs={"type": "date"}),
        }


class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = "__all__"


class FeeForm(forms.ModelForm):
    class Meta:
        model = Fee
        fields = "__all__"
        widgets = {
            "payment_date": forms.DateInput(attrs={"type": "date"}),
        }


class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = "__all__"
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
        }