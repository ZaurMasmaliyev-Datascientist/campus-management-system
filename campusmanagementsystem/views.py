from django.shortcuts import render
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from .models import Student
def home(request):
    context = {
        'students_count': Student.objects.count(),
        'teachers_count': 15,
        'courses_count': 30,
    }
    return render(request, 'home.html', context)
def student_list(request):
    search_query = request.GET.get('q', '')
    students = Student.objects.all()
    if search_query:
        students = students.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(student_number__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    students = students.order_by('last_name', 'first_name')
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
    context = {
        'students': page_obj,
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'students.html', context)
