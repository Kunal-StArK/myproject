from django.http import HttpResponse
from django.shortcuts import render



def homePage(request):
    data={
        'title' : 'Home Page new',
        'p': 'This is come form views data',
        'p1': ['kunal' , 'ravi','radha','radhika'],
        'number' : [10,20,30,40,50,60,70,80,90],
        'student_detail' : [
            {'name' : 'pardeep', 'phone' : 9876543215},
            {'name': 'testing', 'phone' :6545769879},
            {'name': 'stark', 'phone' :8751246757}
        ]
    }
    return render(request ,"index.html", data)

def aboutUs(request):
    return HttpResponse("Welcome to my project")

def Course(request):
    return HttpResponse("Welcome to my course")

def courseDetails(request, courseid):
    return HttpResponse(courseid)

