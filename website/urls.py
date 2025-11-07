from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
   path("", views.home, name="home"),
   path("choose/", views.choose, name="choose"),
   path("admins/", views.admins, name="admins"),
   path("welcome/", views.welcome, name="welcome"),
   path("signup/", views.signup, name="signup"),
   path("login/", views.student_login, name="login"),
   path("logout/", views.student_logout, name="logout"),
   path("users/", views.all_users, name="all_users"),
   path('teacher/login/', views.teacher_login, name='teacher_login'),
   path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
   path('teacher/add-student/', views.add_student, name='add_student'),
   path('teacher/edit-student/<int:student_id>/', views.edit_student, name='edit_student'),
   path('teacher/delete-student/<int:student_id>/', views.delete_student, name='delete_student'),
   path('teacher/logout/', views.teacher_logout, name='teacher_logout'),
]