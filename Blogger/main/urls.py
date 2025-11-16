from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home_view, name='home_view'),
    path('add/', views.add_post, name='add_post'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),   
    path('post/<int:post_id>/update/', views.update_post, name='update_post'),  
    path('post/<int:post_id>/delete/', views.delete_post, name='delete_post'),
]

