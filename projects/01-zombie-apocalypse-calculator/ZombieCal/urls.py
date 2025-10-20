from django.urls import path, include
from ZombieCal import views
urlpatterns = [
    path('calculate/',views.about),
]