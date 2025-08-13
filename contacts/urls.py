from django.urls import path
from . import views

app_name = "contacts"

urlpatterns = [
    path("add/", views.contact_create, name="contact_add"),
    path("success/", views.contact_success, name="contact_success"),
    path("list/", views.contact_list, name="contact_list"),
    path("feedback/", views.feedback, name="feedback"),
]
