movies = {
    "action": ["War", "Pathan", "Avengers"],
    "comedy": ["Hera Pheri", "Welcome", "Dhamaal"],
    "horror": ["The Conjuring", "Annabelle", "Insidius"],
    "romance": ["Veer-Zaara", "Jab We Met", "Aashiqui 2"],
    "sci-fi": ["Interstellar", "Inception", "The Matrix"]
}

def recommend_movies(genre):
    genre = genre.lower().strip()

    if genre in movies:
        print("\nRecommended Movies:")

        for movie in movies[genre]:
            print("-", movie)

    else:
        print("Sorry! Genre not available")

def main():
    print("--- MOVIE RECOMMENDATIONS SYSTEM ---")
    print("Available Genres:", ", ".join(movies.keys()))

    genre = input("\nEnter your favourite genre: ")

    recommend_movies(genre)

if __name__ == "__main__":
    main()
