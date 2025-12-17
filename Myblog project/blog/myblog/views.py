from django.shortcuts import render,HttpResponse

# Create your views here.

def logout(request):
    return render(request,'signin.html')

def football(request):
    slide_image='images/cricket.jpeg'
    return render(request,'homepage.html',{'slide_image':slide_image})

def crickets(request):
    slide_image='images/football.jpeg'
    return render(request,'homepage2.html',{'slide_image':slide_image})
