from django.urls import path
from . import views

urlpatterns = [
    path('', views.lobby, name='lobby'),
    path('dashboard/', views.index, name='index'),
    path('add/', views.add_medicine, name='add_medicine'),
    path('edit/<int:pk>/', views.edit_medicine, name='edit_medicine'),
    path('delete/<int:pk>/', views.delete_medicine, name='delete_medicine'),
    path('about/', views.about, name='about'),
]
