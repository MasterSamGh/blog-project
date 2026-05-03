from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.post_show, name='post_show'),
    path('details/<int:id>/', views.post_details, name='details'),
    path('create/', views.post_create, name='create'),
    path('update/<int:id>/', views.post_update, name='update'),
    path('delete/<int:id>/', views.post_delete, name='delete'),
]
