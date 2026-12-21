from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('doctors/', doctor_list, name='doctor_list'),
    path('department/<str:dept_name>/', department_doctors, name='department'),
    path('doctor/<int:doctor_id>/', doctor_detail, name='doctor_detail'),
    path('enquiry/', enquiry, name='enquiry'),
    path('about/', about, name='about'),
]