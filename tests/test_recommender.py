from src.recommender import Song, UserProfile, Recommender
from reliability.recommendation_assessor import assess_recommendation_confidence

def make_small_recommender() -> Recommender:
    songs = [
        Song(
            id=1,
            title="Test Pop Track",
            artist="Test Artist",
            genre="pop",
            mood="happy",
            energy=0.8,
            tempo_bpm=120,
            valence=0.9,
            danceability=0.8,
            acousticness=0.2,
        ),
        Song(
            id=2,
            title="Chill Lofi Loop",
            artist="Test Artist",
            genre="lofi",
            mood="chill",
            energy=0.4,
            tempo_bpm=80,
            valence=0.6,
            danceability=0.5,
            acousticness=0.9,
        ),
    ]
    return Recommender(songs)


def test_recommend_returns_songs_sorted_by_score():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    results = rec.recommend(user, k=2)

    assert len(results) == 2
    # Starter expectation: the pop, happy, high energy song should score higher
    assert results[0].genre == "pop"
    assert results[0].mood == "happy"


def test_explain_recommendation_returns_non_empty_string():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    song = rec.songs[0]

    explanation = rec.explain_recommendation(user, song)
    assert isinstance(explanation, str)
    assert explanation.strip() != ""

def test_assessor_returns_high_confidence_for_strong_matches():
    user_prefs = {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.8,
        "likes_acoustic": False,
    }

    recommendations = [
        (
            {"title": "Sunrise Avenue", "artist": "Neon Harbor", "genre": "pop", "mood": "happy"},
            92.0,
            ["matches your favorite genre (+35)", "matches your favorite mood (+30)"],
        ),
        (
            {"title": "City Lights", "artist": "Velvet Parade", "genre": "pop", "mood": "happy"},
            84.0,
            ["matches your favorite genre (+35)", "matches your favorite mood (+30)"],
        ),
        (
            {"title": "Golden Hour", "artist": "Paper Satellites", "genre": "pop", "mood": "happy"},
            80.0,
            ["matches your favorite genre (+35)", "matches your favorite mood (+30)"],
        ),
    ]

    result = assess_recommendation_confidence(user_prefs, recommendations)

    assert result["level"] == "high"
    assert result["should_warn"] is False
    assert result["confidence"] >= 0.75


def test_assessor_returns_low_confidence_for_weak_matches():
    user_prefs = {
        "favorite_genre": "rock",
        "favorite_mood": "intense",
        "target_energy": 0.9,
        "likes_acoustic": False,
    }

    recommendations = [
        (
            {"title": "Quiet Tides", "artist": "Moonlit Grove", "genre": "ambient", "mood": "calm"},
            38.0,
            ["energy is close to your target (+20.0)"],
        ),
        (
            {"title": "Soft Ember", "artist": "Cedar Lane", "genre": "jazz", "mood": "relaxed"},
            35.0,
            ["energy is close to your target (+18.0)"],
        ),
        (
            {"title": "Still Water", "artist": "Winter Canvas", "genre": "classical", "mood": "serene"},
            30.0,
            ["energy is close to your target (+16.0)"],
        ),
    ]

    result = assess_recommendation_confidence(user_prefs, recommendations)

    assert result["level"] == "low"
    assert result["should_warn"] is True
    assert result["confidence"] < 0.45


def test_assessor_handles_empty_recommendations():
    user_prefs = {
        "favorite_genre": "lofi",
        "favorite_mood": "chill",
        "target_energy": 0.3,
        "likes_acoustic": True,
    }

    result = assess_recommendation_confidence(user_prefs, [])

    assert result["confidence"] == 0.0
    assert result["level"] == "low"
    assert result["should_warn"] is True
    assert "No recommendations were produced." in result["reasons"]


def test_assessor_flags_low_diversity_when_same_artist_repeats():
    user_prefs = {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.8,
        "likes_acoustic": False,
    }

    recommendations = [
        (
            {"title": "Electric Bloom", "artist": "Neon Harbor", "genre": "pop", "mood": "happy"},
            90.0,
            ["matches your favorite genre (+35)", "matches your favorite mood (+30)"],
        ),
        (
            {"title": "Midnight Signal", "artist": "Neon Harbor", "genre": "pop", "mood": "happy"},
            85.0,
            ["matches your favorite genre (+35)", "matches your favorite mood (+30)"],
        ),
        (
            {"title": "Summer Static", "artist": "Neon Harbor", "genre": "pop", "mood": "happy"},
            82.0,
            ["matches your favorite genre (+35)", "matches your favorite mood (+30)"],
        ),
    ]

    result = assess_recommendation_confidence(user_prefs, recommendations)

    assert any("dominated by one artist" in reason.lower() for reason in result["reasons"])
    assert result["confidence"] < 0.75
