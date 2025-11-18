"""
URL configuration for homepageBSM project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path, include
from homepageBSM import views

urlpatterns = [
    path('',views.homepage_view, name='home_html'),
    path('about/', views.about_view, name='about_html'),
    path('contact/', views.contact_view, name='contact_html'),
    path('login/', views.login_view, name='login_html'),
    path('admin/', admin.site.urls),
]
