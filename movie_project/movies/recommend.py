import os
import pandas as pd
from django.conf import settings
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_excel(os.path.join(settings.BASE_DIR, "real_movies_with_posters.xlsx")).fillna("")

vectorizer = TfidfVectorizer()
tfid_matrix = vectorizer.fit_transform(movies["Description"])

similarity_matrix = cosine_similarity(tfid_matrix)


def recommend(movie_title, n=3):
    idx = movies.index[movies["Title"] == movie_title][0]
    scores = list(enumerate(similarity_matrix[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = scores[1:n + 1]
    result = []
    for i, score in scores:
        if score != 0:
            result.append(movies.iloc[i].to_dict())
    return result
