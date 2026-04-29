from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='fourthApp_home'),
    path('<str:page>.html', views.page, name='fourthApp_page'),
]
