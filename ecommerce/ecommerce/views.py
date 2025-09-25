from django.shortcuts import render
def home(request):
    context = {
        "home_page": "This is the home page"

    }
    return render(request,'home.html',context)
def about(request):
    context ={
        "home_page" : "This is the about page"
    }
    return render(request,'about.html',context)