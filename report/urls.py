from django.urls import path
from . import views

urlpatterns = [
    path('clients/', views.client_list, name='client_list'),
    path('bookings/', views.bookings, name='bookings'),
    path('details/', views.details, name='details'),
]