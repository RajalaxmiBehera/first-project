from django.shortcuts import render

# Create your views here.
def Table(request):
    return render(request,'Table.html')
def StudentLogin(request):
    return render(request,'StudentLogin.html')
def Website(request):
    return render(request,'Website.html')
def Flipcart(request):
    return render(request,'Flipcart.html')