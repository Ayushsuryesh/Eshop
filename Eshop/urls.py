from django.urls import path
from Eshop import views


urlpatterns = [
    path('base/', views.base,name='base'),
]
