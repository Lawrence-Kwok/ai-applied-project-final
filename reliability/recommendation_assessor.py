from typing import Dict, List, Tuple


def assess_recommendation_confidence(
    user_prefs: Dict,
    recommendations: List[Tuple[Dict, float, List[str]]],
) -> Dict[str, object]:
    """
    Evaluate how reliable the top recommendations are.

    Returns:
    - confidence: float from 0.0 to 1.0
    - level: "low" | "medium" | "high"
    - reasons: list[str]
    - should_warn: bool
    """
    if not recommendations:
        return {
            "confidence": 0.0,
            "level": "low",
            "reasons": ["No recommendations were produced."],
            "should_warn": True,
        }

    confidence = 0.0
    reasons: List[str] = []

    scores = [score for _, score, _ in recommendations]
    top_score = scores[0]
    avg_score = sum(scores) / len(scores)

    if top_score >= 80:
        confidence += 0.35
        reasons.append("Top recommendation is a strong match.")
    elif top_score >= 60:
        confidence += 0.20
        reasons.append("Top recommendation is a moderate match.")
    else:
        reasons.append("Top recommendation score is weak.")

    if avg_score >= 60:
        confidence += 0.25
        reasons.append("Average score across recommendations is solid.")
    else:
        reasons.append("Average score across recommendations is relatively low.")

    genre_matches = sum(
        1 for song, _, _ in recommendations
        if song["genre"] == user_prefs["favorite_genre"]
    )
    mood_matches = sum(
        1 for song, _, _ in recommendations
        if song["mood"] == user_prefs["favorite_mood"]
    )

    if genre_matches >= 2 or mood_matches >= 2:
        confidence += 0.20
        reasons.append("Multiple recommendations align with key user preferences.")
    else:
        reasons.append("Few recommendations align directly with genre or mood preferences.")

    unique_artists = len({song["artist"] for song, _, _ in recommendations})
    if unique_artists >= 2:
        confidence += 0.20
        reasons.append("Results show at least some artist diversity.")
    else:
        confidence -= 0.10
        reasons.append("Results are dominated by one artist.")

    confidence = max(0.0, min(confidence, 1.0))

    if confidence >= 0.75:
        level = "high"
        should_warn = False
    elif confidence >= 0.45:
        level = "medium"
        should_warn = True
    else:
        level = "low"
        should_warn = True

    return {
        "confidence": confidence,
        "level": level,
        "reasons": reasons,
        "should_warn": should_warn,
    }