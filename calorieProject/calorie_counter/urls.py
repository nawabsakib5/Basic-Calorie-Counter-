from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('view_item/<int:pk>/', view_item, name='view_item'),
    path('edit_item/<int:pk>/', edit_item, name='edit_item'),
    path('delete_item/<int:pk>/', delete_item, name='delete_item'),
]
