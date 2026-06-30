from django.urls import path
from . import views

urlpatterns = [

    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # -------------------------
    # Home
    # -------------------------
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # =========================
    # Department
    # =========================
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.add_department, name='add_department'),
    path('departments/edit/<int:pk>/', views.edit_department, name='edit_department'),
    path('departments/delete/<int:pk>/', views.delete_department, name='delete_department'),

    # =========================
    # Course
    # =========================
    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.add_course, name='add_course'),
    path('courses/edit/<int:pk>/', views.edit_course, name='edit_course'),
    path('courses/delete/<int:pk>/', views.delete_course, name='delete_course'),

    # =========================
    # Subject
    # =========================
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/add/', views.add_subject, name='add_subject'),
    path('subjects/edit/<int:pk>/', views.edit_subject, name='edit_subject'),
    path('subjects/delete/<int:pk>/', views.delete_subject, name='delete_subject'),

    # =========================
    # Faculty
    # =========================
    path('faculty/', views.faculty_list, name='faculty_list'),
    path('faculty/add/', views.add_faculty, name='add_faculty'),
    path('faculty/edit/<int:pk>/', views.edit_faculty, name='edit_faculty'),
    path('faculty/delete/<int:pk>/', views.delete_faculty, name='delete_faculty'),

    # =========================
    # Student
    # =========================
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/edit/<int:pk>/', views.edit_student, name='edit_student'),
    path('students/delete/<int:pk>/', views.delete_student, name='delete_student'),
    path('students/search/', views.search_student, name='search_student'),

    # =========================
    # Attendance
    # =========================
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.add_attendance, name='add_attendance'),
    path('attendance/edit/<int:pk>/', views.edit_attendance, name='edit_attendance'),
    path('attendance/delete/<int:pk>/', views.delete_attendance, name='delete_attendance'),
    path('attendance/student/<int:student_id>/', views.student_attendance, name='student_attendance'),

    # =========================
    # Examination
    # =========================
    path('examinations/', views.examination_list, name='examination_list'),
    path('examinations/add/', views.add_examination, name='add_examination'),
    path('examinations/edit/<int:pk>/', views.edit_examination, name='edit_examination'),
    path('examinations/delete/<int:pk>/', views.delete_examination, name='delete_examination'),

    # =========================
    # Result
    # =========================
    path('results/', views.result_list, name='result_list'),
    path('results/add/', views.add_result, name='add_result'),
    path('results/edit/<int:pk>/', views.edit_result, name='edit_result'),
    path('results/delete/<int:pk>/', views.delete_result, name='delete_result'),
    path('results/student/<int:student_id>/', views.student_results, name='student_results'),

    # =========================
    # Fee
    # =========================
    path('fees/', views.fee_list, name='fee_list'),
    path('fees/add/', views.add_fee, name='add_fee'),
    path('fees/edit/<int:pk>/', views.edit_fee, name='edit_fee'),
    path('fees/delete/<int:pk>/', views.delete_fee, name='delete_fee'),

    # =========================
    # Notice
    # =========================
    path('notices/', views.notice_list, name='notice_list'),
    path('notices/add/', views.add_notice, name='add_notice'),
    path('notices/edit/<int:pk>/', views.edit_notice, name='edit_notice'),
    path('notices/delete/<int:pk>/', views.delete_notice, name='delete_notice'),

    

]