from django.http import HttpResponse
def sayhello (request):
    return  HttpResponse("hello world! it my first progect")

def studentname(request,name):
    return HttpResponse("profile page")
def studentname(request,name):
    return HttpResponse(f"student name is{name}")
 
def course(requet,course):
     return HttpResponse(F"COURS ID {course}")

from django.shortcuts import render

def hobbies(request):
    my_hobbies = ["coking","reading","singing","coding"]
    return render(request,'index.html',{'hobbies': my_hobbies})

def asma(request):
    my_hobbies = ["reading", "cooking", "singing"]
    return render(request, 'asma.html', {'hobbies': my_hobbies})


# log in form

from django.shortcuts import render

def contact_view(request):
    name = request.GET.get('name', '')
    email = request.GET.get('email', '')
    message = request.GET.get('message', '')

    # Agar form submit hua hai to data show karo
    submitted = False
    if name or email or message:
        submitted = True

    context = {
        'name': name,
        'email': email,
        'message': message,
        'submitted': submitted,
    }
    return render(request, 'contact.html', context)




from django.shortcuts import render

def contact_view(request):
    name = ''
    email = ''
    message = ''
    submitted = False

    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')
        submitted = True

    context = {
        'name': name,
        'email': email,
        'message': message,
        'submitted': submitted,
    }
    return render(request, 'contact.html', context )