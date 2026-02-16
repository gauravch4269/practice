from django.shortcuts import render, HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages

# Create your views here. # This is URL dispatcher
def index(request):
    context={
        "variable1":"this is variable",
        "variable2":"this is variable2"
        #sending variable to html file

    }
    return render(request, 'index.html', context) #request ke baad html file name likhna hai and context tab likhna hai variable use karenge
    #return HttpResponse("this is homepage")
def about(request):
    return render(request, 'about.html')
    #return HttpResponse("this is about page")
def service(request):
    return render(request, 'services.html')
    #return HttpResponse("this is service page")
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        contact = Contact(
            name=name,
            email=email,
            phone=phone,
            
        )
        contact.save()
        messages.success(request, "Your submission was successfull !")

    return render(request, "contact.html")
    #return HttpResponse("this is contact page")