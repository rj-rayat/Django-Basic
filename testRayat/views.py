from django.http import HttpResponse
from django.shortcuts import render


def homePage(request):
    data={
        'title': 'Home',
        'text':'I am Rj Rayat',
        'subject':['bangla', 'English', 'Math'],
        'info':[
            {'name':'Rayat', 'skill':'Programming'},
            {'name':'Esrat', 'skill':'Language'}
        ],
    }
    return render(request, 'index.html', data)
def aboutUs(request):
    return HttpResponse("About")
def service(request):
    return HttpResponse("Service")
def serviceId(request, serviceId):
    return HttpResponse(serviceId)

