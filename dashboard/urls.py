from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('profile/save/', views.profile_save, name='profile_save'),
    path('habit/create/', views.habit_create, name='habit_create'),
    path('habit/<int:pk>/delete/', views.habit_delete, name='habit_delete'),
    path('habit/toggle/', views.habit_toggle, name='habit_toggle'),
    path('tarot/', views.tarot_draw, name='tarot_draw'),
    path('dice/', views.dice_roll, name='dice_roll'),
    path('news/react/', views.news_react, name='news_react'),
    path('news/refresh/', views.news_refresh, name='news_refresh'),
    path('adaptation/reset/', views.adaptation_reset, name='adaptation_reset'),
]