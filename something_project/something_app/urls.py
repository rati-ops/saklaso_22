from django.urls import path
from . import views

urlpatterns = [
    path('item-report/', views.item_report, name='item_report'),
]