from django.urls import path
from .views import *


urlpatterns = [
    path('get-all-player/', get_all_players_api),
    path('insert-player/', insert_player_api),
    path('insert-team/', insert_team_api),
    path('update-player/<int:pk>/', update_player_api),
    path('partial-update-player/<int:pk>/', partial_update_player_api),
    path('delete-player/<int:pk>/', delete_player_api),
    path('get-one-player/<int=pk>/', get_one_player_api),


]