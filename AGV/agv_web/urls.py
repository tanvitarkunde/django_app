from django.urls import path
from . import views

urlpatterns = [
    path("",views.home, name='Agv-home'),
    path("about/",views.about, name='Agv-about'),
]