# yourfullname/urls.py  (create this file)
from django.urls import path
from . import views

urlpatterns = [
    path("", views.cv, name="cv"),
    
]
