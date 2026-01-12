from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def students (request):
    studentsData = [
        {'id': 1, 'name': 'Nitin Saxena', 'age': 25}
    ]
    return HttpResponse(studentsData)