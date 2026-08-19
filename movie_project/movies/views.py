from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .recommend import movies, recommend


def get_liked(request):
    return set(int(i) for i in request.session.get("liked_movies", []))

def all_movies():
    items = movies.to_dict("records")
    for i, m in enumerate(items):
        m["id"] = i
    return items

def recommended_movies(liked_ids, top_n=6):
    seen = set()
    result = []
    for i in liked_ids:
        for m in recommend(movies.iloc[i]["Title"], top_n):
            if m["Title"] not in seen:
                seen.add(m["Title"])
                result.append(m)
    by_title = {m["Title"]: m for m in all_movies()}
    for m in result:
        m["id"] = by_title[m["Title"]]["id"]
        m["liked"] = False
    return result

def home(request):
    liked_ids = get_liked(request)
    items = all_movies()
    for m in items:
        m["liked"] = m["id"] in liked_ids
    return render(request, "movies/home.html", {"movies": items})


def liked_movies(request):
    liked_ids = get_liked(request)
    items = all_movies()
    for m in items:
        m["liked"] = m["id"] in liked_ids

    liked = [m for m in items if m["id"] in liked_ids]
    return render(request, "movies/liked.html", {"movies": liked})


def recommendations(request):
    liked_ids = get_liked(request)
    recs = recommended_movies(liked_ids, top_n=6)
    return render(request, "movies/recommendations.html", {"movies": recs})


@require_POST
def toggle_like(request, movie_id):
    if movie_id < 0 or movie_id >= len(movies):
        return JsonResponse({"error": "not found"}, status=404)

    liked = get_liked(request)
    if movie_id in liked:
        liked.discard(movie_id)
        status = False
    else:
        liked.add(movie_id)
        status = True
    request.session["liked_movies"] = sorted(liked)
    return JsonResponse({"liked": status})
