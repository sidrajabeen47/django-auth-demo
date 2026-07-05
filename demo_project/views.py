# from django.http import HttpResponse

# def home(req):
#     return HttpResponse("This is home page")

from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def login_view(request):
    username_correct = 'sidra57'
    password_correct = 'Sidra@57'
    context = {}
    
    if request.method == 'POST':
        user_input = request.POST.get('username')
        pass_input = request.POST.get('password')
        
        if user_input == username_correct and pass_input == password_correct:
            context['username'] = user_input
            return render(request, 'login.html', context)
        else:
            context['error'] = "Invalid username or password."
            
    return render(request, 'login.html', context)


def contact_view(request):
    return render(request, 'contact.html')


def about_view(request):
    return render(request, 'about.html')