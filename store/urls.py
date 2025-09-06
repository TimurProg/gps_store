from django.urls import path
from . import views

urlpatterns = [
    path('', views.tracker_list, name='tracker_list'),
    path('tracker/<int:pk>/', views.tracker_detail, name='tracker_detail'),
    path('add_to_cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('remove_from_cart/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),
    path('review/delete/<int:pk>/', views.delete_review, name='delete_review'),
]
