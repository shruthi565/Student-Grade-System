from django.contrib import admin
from django.urls import path, include
from classroom import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('add-student/', views.add_student, name='add_student'),
    path('students/', views.student_list, name='student_list'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('classroom.urls')),

    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]