from django.urls import path
from . import views


urlpatterns = [
    path("", views.movie_home, name="movie_home"),
]