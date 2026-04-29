"""
URL configuration for mediplus project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('user_views',views.user_views),
    path('userdelete/<int:id>',views.userdelete,name="userdelete"),
    path('user_update/<int:id>',views.user_update,name="userupdate"),
    path('user_update/userupdates/<int:id>',views.userupdates,name="userupdates"),
    path('doctor_detail',views.doctor_detail),
    path('doctor_view',views.doctor_view),
    path('doctordelete/<int:id>',views.doctordelete,name="doctordelete"),
    path('doctorupdate/<int:id>',views.doctorupdate,name="doctorupdate"),
    path('doctorupdate/doctor_update/<int:id>',views.doctor_update,name="doctor_update"),
    path('appointmentadmin_view',views.appointmentadmin_view),
  
]
