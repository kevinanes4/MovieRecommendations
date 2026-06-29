import unittest
from pathlib import Path
import main


class MovieRecommendationTests(unittest.TestCase):
    def test_returns_movie_for_known_genre(self):
        csv_file = Path(__file__).with_name("movies.csv")
        movies = main.load_movies(csv_file)

        recommendation = main.get_recommendation_for_genre("horror", movies)

        self.assertIsNotNone(recommendation)
        self.assertIn(recommendation, [movie["title"] for movie in movies if movie["genre"].lower() == "horror"])

    def test_returns_none_for_unknown_genre(self):
        csv_file = Path(__file__).with_name("movies.csv")
        movies = main.load_movies(csv_file)

        recommendation = main.get_recommendation_for_genre("romance", movies)

        self.assertIsNone(recommendation)

    def test_extracts_titles_from_api_payload(self):
        payload = {
            "results": [
                {"title": "The Shining"},
                {"title": "The Others"},
            ]
        }

        titles = main.extract_titles_from_api_payload(payload)

        self.assertEqual(titles, ["The Shining", "The Others"])

    def test_extracts_titles_from_omdb_payload(self):
        payload = {
            "Search": [
                {"Title": "The Shining"},
                {"Title": "The Others"},
            ]
        }

        titles = main.extract_titles_from_api_payload(payload)

        self.assertEqual(titles, ["The Shining", "The Others"])

    def test_matches_requested_genre_from_detail_payload(self):
        payload = {"Genre": "Horror, Mystery, Thriller"}

        self.assertTrue(main.matches_requested_genre(payload, "horror"))
        self.assertFalse(main.matches_requested_genre(payload, "comedy"))

    def test_matches_genre_aliases(self):
        movies = [
            {"genre": "Family", "title": "Paddington"},
            {"genre": "Sci-Fi", "title": "Dune"},
        ]

        self.assertEqual(main.get_recommendation_for_genre("kids", movies), "Paddington")
        self.assertEqual(main.get_recommendation_for_genre("sci-fi", movies), "Dune")

    def test_filters_out_genre_like_titles(self):
        movies = [
            {"genre": "Horror", "title": "Horror"},
            {"genre": "Horror", "title": "The Conjuring"},
        ]

        self.assertEqual(main.get_recommendation_for_genre("horror", movies), "The Conjuring")

    def test_identifies_movie_results_for_omdb(self):
        item = {"Title": "American Horror Story", "Type": "series", "imdbID": "tt1844624"}

        self.assertFalse(main.is_movie_result(item))

    def test_select_recommendation_prefers_tmdb_details(self):
        movie, source, plot = main.select_recommendation("horror", [], tmdb_titles=["The Conjuring"])

        self.assertEqual(movie, "The Conjuring")
        self.assertEqual(source, "TMDB")


if __name__ == "__main__":
    unittest.main()
