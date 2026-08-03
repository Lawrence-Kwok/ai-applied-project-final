# Applied AI Project Final

## Project Summary

The final project extends the music recommender base project from module 3, which is a 
lightweight, rule-based recommendation system that loads in song metadata from a given CSV file 
and ranks them according to a specified scoring forumla. It compares each song to the listeners 
preferred genre and mood, energy level, acousticness, and returns the top matches.

The final project extends the original music recommender by adding a reliability and evaluation 
layer inspired by agent safety and testing workflows. In addition to scoring songs by genre, 
mood, energy, and acousticness, the system now checks whether its recommendations are strong, 
diverse, and well-explained before returning them. This makes the recommender more trustworthy 
by helping detect weak matches, low-confidence outputs, and cases where the system should warn 
the user instead of presenting results as fully reliable.

## Architecture Overview

The system diagram labeled as architecture.mmd is a high level overview of the recommendation 
process. The first half of the diagram is the pre-existing process of the music recommender 
system where it ingests a pre-defined list of songs and the user preferences, then evaluates
the list of songs and scores them by its similarity to the user preferences. It then takes a
specified K-number of songs and prints out the results. If the user decides to run reliability /
confidence asssessments, the user can list that as an option in initial recommendation call which it will execute upon the conclusion of the recommendation ranking and will return the 
confidence rating and any issues in the case of a low confidence issuance. This appears as a 
print statement below the printed ranking for human review. 

## Setup Instructions
### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main 
```

### Running Tests

Run the starter tests with:

```bash
python -m pytest -v tests/test_recommender.py
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Top recommendations for 'High-Energy Pop':

============================================================
1. Sunrise City by Neon Echo
   Score   : 96.20
   Genre   : pop
   Mood    : happy
   Reasons :
   - matches your favorite genre (+35)
   - matches your favorite mood (+30)
   - energy is close to your target (+23.0)
   - acousticness fits your preference (+8.2)
------------------------------------------------------------
2. Gym Hero by Max Pulse
   Score   : 68.75
   Genre   : pop
   Mood    : intense
   Reasons :
   - matches your favorite genre (+35)
   - energy is close to your target (+24.2)
   - acousticness fits your preference (+9.5)
------------------------------------------------------------
3. Rooftop Lights by Indigo Parade
   Score   : 58.00
   Genre   : indie pop
   Mood    : happy
   Reasons :
   - matches your favorite mood (+30)
   - energy is close to your target (+21.5)
   - acousticness fits your preference (+6.5)
------------------------------------------------------------
4. Neon District by Kilo Phase
   Score   : 33.90
   Genre   : techno
   Mood    : euphoric
   Reasons :
   - energy is close to your target (+24.5)
   - acousticness fits your preference (+9.4)
------------------------------------------------------------
5. Storm Runner by Voltline
   Score   : 33.75
   Genre   : rock
   Mood    : intense
   Reasons :
   - energy is close to your target (+24.8)
   - acousticness fits your preference (+9.0)
------------------------------------------------------------
Recommendation Confidence
   Score   : 0.75
   Level   : high
   Warning : False
   - Top recommendation is a strong match.
   - Average score across recommendations is relatively low.
   - Multiple recommendations align with key user preferences.
   - Results show at least some artist diversity.
============================================================

Top recommendations for 'Chill Lofi':

============================================================
1. Library Rain by Paper Lanterns
   Score   : 64.85
   Genre   : lofi
   Mood    : chill
   Reasons :
   - matches your favorite genre (+35)
   - energy is close to your target (+21.3)
   - acousticness fits your preference (+8.6)
------------------------------------------------------------
2. Focus Flow by LoRoom
   Score   : 62.80
   Genre   : lofi
   Mood    : focused
   Reasons :
   - matches your favorite genre (+35)
   - energy is close to your target (+20.0)
   - acousticness fits your preference (+7.8)
------------------------------------------------------------
3. Midnight Coding by LoRoom
   Score   : 61.60
   Genre   : lofi
   Mood    : chill
   Reasons :
   - matches your favorite genre (+35)
   - energy is close to your target (+19.5)
   - acousticness fits your preference (+7.1)
------------------------------------------------------------
4. Velvet Dawn by Aster Vale
   Score   : 34.20
   Genre   : classical
   Mood    : serene
   Reasons :
   - energy is close to your target (+24.5)
   - acousticness fits your preference (+9.7)
------------------------------------------------------------
5. Spacewalk Thoughts by Orbit Bloom
   Score   : 32.20
   Genre   : ambient
   Mood    : chill
   Reasons :
   - energy is close to your target (+23.0)
   - acousticness fits your preference (+9.2)
------------------------------------------------------------
Recommendation Confidence
   Score   : 0.60
   Level   : medium
   Warning : True
   - Top recommendation is a moderate match.
   - Average score across recommendations is relatively low.
   - Multiple recommendations align with key user preferences.
   - Results show at least some artist diversity.
============================================================

Top recommendations for 'Deep Intense Rock':

============================================================
1. Storm Runner by Voltline
   Score   : 97.50
   Genre   : rock
   Mood    : intense
   Reasons :
   - matches your favorite genre (+35)
   - matches your favorite mood (+30)
   - energy is close to your target (+23.5)
   - acousticness fits your preference (+9.0)
------------------------------------------------------------
2. Gym Hero by Max Pulse
   Score   : 62.50
   Genre   : pop
   Mood    : intense
   Reasons :
   - matches your favorite mood (+30)
   - energy is close to your target (+23.0)
   - acousticness fits your preference (+9.5)
------------------------------------------------------------
3. Neon District by Kilo Phase
   Score   : 33.65
   Genre   : techno
   Mood    : euphoric
   Reasons :
   - energy is close to your target (+24.2)
   - acousticness fits your preference (+9.4)
------------------------------------------------------------
4. Mirrorball Static by Juniper Glow
   Score   : 32.60
   Genre   : funk
   Mood    : playful
   Reasons :
   - energy is close to your target (+24.0)
   - acousticness fits your preference (+8.6)
------------------------------------------------------------
5. Sunrise City by Neon Echo
   Score   : 32.45
   Genre   : pop
   Mood    : happy
   Reasons :
   - energy is close to your target (+24.2)
   - acousticness fits your preference (+8.2)
------------------------------------------------------------
Recommendation Confidence
   Score   : 0.75
   Level   : high
   Warning : False
   - Top recommendation is a strong match.
   - Average score across recommendations is relatively low.
   - Multiple recommendations align with key user preferences.
   - Results show at least some artist diversity.

   ## Design Decisions

   In terms of determining enhancements and trade-offs, the current state of the
   reliability testing and confidence checker was made as an second phase evaluation rather
   than something that was embedded into the original workflow, as seen by the system
   diagram where the reliability and confidence check happens after the original 
   recommendation has been completed. This helps to preserve the original logic of the 
   system and becomes a modular add-on rather than mix the logic, which can force the 
   original functionality of the system to be altered if so. As a result, the downside
   is that it currently has no method of influencing the recommendations made prior to the
   reliability and confidence checking as it is a prior step in the process.

   ## Testing Summary

  The testing process showed that the original recommendation logic worked reliably for strong 
  preference matches, especially when songs aligned clearly with the user’s target genre and 
  mood. The added reliability tests also confirmed that the confidence assessor could 
  distinguish between strong, weak, empty, and low-diversity recommendation sets, which made 
  the system more transparent and easier to evaluate. What did not work as well was the 
  consistency of lower-ranked recommendations, since exact genre and mood matching still 
  dominates the scoring system and can leave later results feeling less relevant. Overall, I 
  learned that adding a reliability layer does not fix the underlying ranking logic by itself, 
  but it does make the system more honest about when its outputs are trustworthy and when they 
  should be treated more cautiously.

  ## Reflection
  In terms of AI in both aspects of LLM-assisted development and the addition of the reliability
  and confidence checker/harness, it is still on the user to verify the information given and 
  ensure that the information matches what is shown. As much as the system is automated or   
  scored it still doesn't replace the judgement and responsibility of the user to verify that
  what is being suggested is the optimal or good enough solution to implement, and to course 
  correct the behavior in so. As with ongoing AI usage, its also good to recognize situations
  when giving it certain sizes of context and what kinds of context is good, in order to get 
  more accurate responses as well as conserving your usage wisely. 