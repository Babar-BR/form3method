
from django.urls import path
from .views import *
urlpatterns = [
  path('show/',show,name='show')
]
