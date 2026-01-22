from django.urls import path,include
from . import views

from rest_framework import routers
from .views import AddressViewSet
router = routers.DefaultRouter()
router.register(r'addresses', AddressViewSet)
urlpatterns = [
    path('', views.user_login, name='user_login'),  # your 
    path('dashboard/', views.address_list, name='address_list'),
    path('add/', views.address_create, name='address_create'),
    path('edit/<int:pk>/', views.address_update, name='address_update'),
    path('delete/<int:pk>/', views.address_delete, name='address_delete'),
    path('register/', views.user_register, name='user_register'),
    path('logout/', views.user_logout, name='user_logout'), 
      # ✅ logout URL
    path("api/",include(router.urls),)


]

