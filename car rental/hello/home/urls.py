from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path('', views.index, name='home'),
    path('car/', views.car, name='car'),
    path('contact/', views.contact, name='contact'),
    path('admin/', admin.site.urls),
    path('book/', views.book_now, name='book'),
]
