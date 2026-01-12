from django.urls import path
from . import views

app_name = 'meditation'

urlpatterns = [
    path('', views.index, name='index'),
    path('meditations/', views.meditation_list, name='meditation_list'),
    path('meditations/<int:pk>/', views.meditation_detail, name='meditation_detail'),
    path('exercises/', views.exercise_list, name='exercise_list'),
    path('exercises/<int:pk>/', views.exercise_detail, name='exercise_detail'),
    path('meridians/', views.meridian_list, name='meridian_list'),
    path('meridians/<int:pk>/', views.meridian_detail, name='meridian_detail'),
    path('acupoints/<int:pk>/', views.acupoint_detail, name='acupoint_detail'),
    path('search/', views.search, name='search'),
]