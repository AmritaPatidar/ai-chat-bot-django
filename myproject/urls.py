from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from . import views
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.nav, name='nav'),
    path('home/', views.home, name='home'),  # Added trailing slash for consistency
    path('about/', views.about, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('generate/', views.generate, name='generate'),
    path('services/', views.services, name='services'),  # Fixed view function name
    path('login/', views.login, name='login'),
  
    # path('chat/', views.chat_with_gemini, name='chat'),
]




