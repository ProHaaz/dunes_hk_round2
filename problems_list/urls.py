from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index),
    path('admin/', views.timer),
    path('admin/start/', views.start_timer, name="start"),
    path('admin/restart/', views.restart_timer, name="restart"),
    path('admin/stop/', views.stop_timer, name="stop"),
]