# core/views.py

from django.shortcuts import render

# Homepage view: Renders the home.html template
def homepage_view(request):
    return render(request, 'homepage.html')