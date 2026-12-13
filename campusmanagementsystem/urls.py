from django.urls import path
from . import views

# Namespace allows us to use 'campusmanagementsystem:student_list' in templates
# This prevents URL name conflicts when you have multiple apps
app_name = 'campusmanagementsystem'
urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.student_list, name='student_list'),
]