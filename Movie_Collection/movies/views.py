from django.shortcuts import render


def movie_home(request):

    movie_list = [
        {
            "title": "Inception",
            "genre": "Science Fiction",
            "rating": 9,
            "available": True,
        },
        {
            "title": "The Lion King",
            "genre": "Animation",
            "rating": 8,
            "available": True,
        },
        {
            "title": "Interstellar",
            "genre": "Science Fiction",
            "rating": 10,
            "available": False,
        },
        {
            "title": "Inside Out",
            "genre": "Animation",
            "rating": 8,
            "available": True,
        },
        {
            "title": "The Batman",
            "genre": "Action",
            "rating": 8,
            "available": False,
        },
    ]

    page_data = {
        "page_title": "Movie Collection",
        "welcome_message": "Discover amazing movies",
        "movies": movie_list,
    }

    return render(
        request,
        "movies/home.html",
        page_data
    )