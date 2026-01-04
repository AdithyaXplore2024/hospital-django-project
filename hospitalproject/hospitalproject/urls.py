"""
URL configuration for hospitalproject project.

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

from hospitalapp import views


urlpatterns = [
    path('admin/', admin.site.urls),

    path('',views.home),
    path('add_doctor/', views.add_doctor, name='add_doctor'),
    path('add_patient/',views.add_patient,name='add_patient'),
     path('all_doctor/', views.all_doctor, name='all_doctor'), 
    path('all_patient/', views.all_patient, name = 'all_patient'),
    path('search_doctor/', views.search_doctor, name = 'search_doctor'),
    path('search_patient/', views.search_patient, name='search_patient'),

    path('delete_doctor', views.delete_doctor, name = 'delete_doctor'),
    path('delete_patient', views.delete_patient, name = 'delete_patient'),
    path('delete_doctor/<int:id>/', views.delete_doctor, name='delete_doctor'),
    path('delete_patient/<int:patient_id>', views.delete_patient, name = 'delete_patient'),#stud_id from views.py using variable rules
    path('update_doctor', views.update_doctor, name='update_doctor'),
    path('update_patient/<int:patient_id>/', views.update_patient, name='update_patient'),
    path('update_doctor/<int:doctor_id>/', views.update_doctor, name='update_doctor'),
    path('viewall_doctor/', views.viewall_doctor, name='viewall_doctor'), 
    path('viewall_doctor/<int:doctor_id>/', views.viewall_doctor, name='viewall_doctor'),
    path('viewall_patient/', views.viewall_patient, name='viewall_patient'),
    path('viewall_patient/<int:patient_id>/', views.viewall_patient, name='viewall_patient'),

    path('Hospital/Update', views.HOSPITAL_UPDATE, name='Hospital_update'),
    path('Hospitals/Update', views.HOSPITALS_UPDATE, name='Hospitals_update'),
    

]
    
    
