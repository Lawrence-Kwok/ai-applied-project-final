# Applied AI Project Final

## Project Summary

The final project extends the music recommender base project from module 3, which is a lightweight, rule-based recommendation system that loads in song metadata from a given CSV file and ranks them according to a specified scoring forumla. It compares each song to the listeners preferred genre and mood, energy level, acousticness, and returns the top matches.

The final project extends the original music recommender by adding a reliability and evaluation layer inspired by agent safety and testing workflows. In addition to scoring songs by genre, mood, energy, and acousticness, the system now checks whether its recommendations are strong, diverse, and well-explained before returning them. This makes the recommender more trustworthy by helping detect weak matches, low-confidence outputs, and cases where the system should warn the user instead of presenting results as fully reliable.

## Architecture Overview

