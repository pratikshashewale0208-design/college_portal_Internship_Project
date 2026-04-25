from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list),
    path('students/<int:id>/', views.student_detail),
    path('login/', views.student_login),
    path('attendance/mark/', views.mark_attendance),
    path('attendance/', views.get_attendance),
    path('marks/add/', views.add_marks),
    path('marks/', views.get_marks),
]