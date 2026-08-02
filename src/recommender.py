from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
import csv

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        if k <= 0 or not self.songs:
            return []

        user_prefs = {
            "favorite_genre": user.favorite_genre,
            "favorite_mood": user.favorite_mood,
            "target_energy": user.target_energy,
            "likes_acoustic": user.likes_acoustic,
        }

        scored_songs = []

        for song in self.songs:
            song_data = {
                "id": song.id,
                "title": song.title,
                "artist": song.artist,
                "genre": song.genre,
                "mood": song.mood,
                "energy": song.energy,
                "tempo_bpm": song.tempo_bpm,
                "valence": song.valence,
                "danceability": song.danceability,
                "acousticness": song.acousticness,
            }
            score, _ = score_song(user_prefs, song_data)
            scored_songs.append((song, score))

        scored_songs.sort(key=lambda item: item[1], reverse=True)
        return [song for song, _ in scored_songs[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        user_prefs = {
            "favorite_genre": user.favorite_genre,
            "favorite_mood": user.favorite_mood,
            "target_energy": user.target_energy,
            "likes_acoustic": user.likes_acoustic,
        }

        song_data = {
            "id": song.id,
            "title": song.title,
            "artist": song.artist,
            "genre": song.genre,
            "mood": song.mood,
            "energy": song.energy,
            "tempo_bpm": song.tempo_bpm,
            "valence": song.valence,
            "danceability": song.danceability,
            "acousticness": song.acousticness,
        }

        score, reasons = score_song(user_prefs, song_data)

        return (
            f"Recommended '{song.title}' by {song.artist} "
            f"with a match score of {score:.1f} because it "
            + ", ".join(reasons)
            + "."
        )

def load_songs(csv_path: str) -> List[Dict]:
    """Reads a CSV file of songs and returns them as a list of dicts with typed fields."""

    print(f"Loading songs from {csv_path}...")
    
    songs = []
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            songs.append({
                "id": int(row["id"]),
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["genre"],
                "mood": row["mood"],
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            })

    print(f"Loaded songs: {len(songs)} ")
    
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Computes a match score and human-readable reasons for one song against user preferences."""
    score = 0
    reasons = []
    
    if song["genre"] == user_prefs["favorite_genre"]:
        score += 35
        reasons.append("matches your favorite genre (+35)")

    if song["mood"] == user_prefs["favorite_mood"]:
        score += 30
        reasons.append("matches your favorite mood (+30)")

    energy_closeness = max(0, 1 - abs(song["energy"] - user_prefs["target_energy"]))
    energy_points = energy_closeness * 25
    score += energy_points
    reasons.append(f"energy is close to your target (+{energy_points:.1f})")

    if user_prefs["likes_acoustic"]:
        acoustic_fit = song["acousticness"]
    else:
        acoustic_fit = 1 - song["acousticness"]

    acoustic_points = acoustic_fit * 10
    score += acoustic_points
    reasons.append(f"acousticness fits your preference (+{acoustic_points:.1f})")

    return (score, reasons)

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, List[str]]]:
    """Scores every song against user preferences and returns the top k, highest-scoring first."""
    scored_songs = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        scored_songs.append((song, score, reasons))

    scored_songs.sort(key=lambda item: item[1], reverse=True)
    return scored_songs[:k]
