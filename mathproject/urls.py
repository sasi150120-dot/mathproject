from django.contrib import admin
from django.urls import path
from mathapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('areaposition/', views.areaposition, name="areaposition"),
    path('', views.areaposition, name="areapositionroot"),
]