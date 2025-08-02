from django.urls import path
from . import views
urlpatterns = [
    path('create_department', views.create_department),
    path('create_designation', views.create_designation),
    path('basic-details', views.create_basic_details),
    path('personal-details', views.create_personal_details),
    path('bank-details', views.create_bank_details),
    path('get_bank_details',views.get_bank_details),
    path('get_personal_details',views.get_personal_details),
    path('get_basic_details',views.get_basic_details),
]
