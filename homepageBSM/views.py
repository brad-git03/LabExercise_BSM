from django.shortcuts import render

# Homepage view: Renders the home.html template
def homepage_view(request):
    return render(request, 'homepage.html')

def about_view(request):
    return render(request, 'about.html')

def contact_view(request):
    return render(request, 'contact.html')

def login_view(request):
    return render(request, 'login.html')