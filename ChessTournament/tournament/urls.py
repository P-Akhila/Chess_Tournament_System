from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    # Player URLs
    path('add-player/', views.add_player, name='add_player'),
    path('players/', views.player_list, name='player_list'),
    path('edit-player/<int:id>/', views.edit_player, name='edit_player'),
    path('delete-player/<int:id>/', views.delete_player, name='delete_player'),

    # Tournament URL
    path('add-tournament/', views.add_tournament, name='add_tournament'),
    path('tournaments/', views.tournament_list, name='tournament_list'),
    path('edit-tournament/<int:id>/', views.edit_tournament, name='edit_tournament'),
    path('delete-tournament/<int:id>/', views.delete_tournament, name='delete_tournament'),
    path('generate-matches/<int:id>/',views.generate_matches,name='generate_matches'),
    path('matches/', views.match_list, name='match_list'),
    path('rankings/', views.rankings, name='rankings'),
]