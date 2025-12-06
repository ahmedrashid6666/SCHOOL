from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add-student.html', views.add_student, name='add_student'),
    path('edit-student/<int:student_id>.html', views.edit_student, name='edit-student'),
    path('view-student/<int:student_id>.html', views.view_student, name='view-student'),
]
