from django.shortcuts import render
# Create your views here.


def home(request):
    return render(request, 'myapp/home.html')

def aboutus(request):
    return render(request, 'myapp/aboutus.html')

def content(request):
    return render(request, 'myapp/content.html')

def contactus(request):
    return render(request, 'myapp/contactus.html')

def faq(request):
    return render(request, 'myapp/faq.html')
