# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

**MusicMuse 2.0**
---

## 2. Intended Use  

The intended use of the recommendation system is to provide songs for the end
users whose profiles or preferences are put into the system. The 1.0 version features 3 
profiles (high pop energy, chill lofi, and deep  intense rock) in  which it compares against 
the songs in the database. The 2.0 update introduces the assessment feature, which provides
more transparency on the confidence/reliability of the recommendation system via an additional
text block denoting its confidence value from 0 to 100 with rationales on why it may recieve its
given score. This is intended for classroom exploration, but future subsequent revisions  or 
further enhancements may cater the end product towards actual usage once fleshed out further.  

## 3. How the Model Works  

The scoring approach is simple in utilizing 4 key criteria:
* genre 
* mood
* energy
* acousticness

Other criteria that is present in the songs csv file is not currently used.  
The model itself assigns a specific weight value to each criteria multiplied 
by the binary or gradient scaled value of each. In other words if its present 
it would recieve x number of points for genre or mood, whereas it would    
recieve a percentage of points dependent on the closesness of energy and    
acousticness. Theres not much changes from the starter logic other than using
a 100 pt grading scale rather than assign arbitrary 1 to 2 pts per category.

## 4. Data  

Song catalog consists of 20 synthetic song profiles, of which pop, lofi, rock,
jazz, and other categories are present as well as moods such as happy, chill, intense, relaxed, or moody being present. Approximately 10 songs were  present  with the project starter files, with 10 additional synthetic song profiles g enerated. In terms of missing parts of musical taste, theres a lack of accounting for length, instruments, and loudness, etc.

## 5. Strengths  

System works really well for finding songs that match the genre and/or mood well. It captures near perfect match song profiles well for the most part, with the top 2 - 3 songs being consistent with the users intended  taste  profiles when examining results. 

## 6. Limitations and Bias 

System currently faces the following biases as follows:
1. Fixed weighing is heavily biased towards genre and mood accounting
for two-thirds of the entire scoring system.
2. Exact match for mood and genre criteria which discounts songs that 
might be a related genre or similar mood due to lack of relational scoring
to adjust for non-exact matches.
3. No current diversity mechanism, which can cause one artists songs to appear
more frequently.
4. Gradient scoring mechanisms carry the least amount of weight despite being
more fair in terms of showing actual relation. 
5. Valence, danceability, and tempo are parameters that aren't currently used 
in this iteration despite being present.

## 7. Evaluation  

In the 1.0 version, The recommender doesn't perform as expected precisely; there were three 
user profiles tested (High Energy Pop, Chill Lofi, and Deep Intense Rock). When  looking at the 
recommendation outputs I looked for the genre then mood fits, then to the energy and 
acousticness. While for the most part the top 2-3 songs
for each category were as expected, there was a huge deviation in the later results where 
energy and acousticness took precedence. Tests were run to  lower the weight or remove the 
genre and mood categories, which greatly  affected the High Energy Pop profile; showing the 
huge impact of their weight in the system which is very binary in terms of scoring. 

In the 2.0 version, it doesn't affect the initial ranking which remains unchanged, however it
adds an additional step in the process for checking if its a good output or not which might need
some further tuning to excacerbate the impact of having only a singular artist. It a

## 8. Future Work  

With the 1.0 version, gradient scaling needs to be considered for all scoring categories for 
more robust and effective results. Currently its an all or 
nothing scoring system, which is good for near perfect matches but heavily
disadvantages relatable songs that the user may like in favor of songs that
score better on the gradient scale categories. In addition adding more criteria would help 
better refine the results to be more specified as with
all queries, but hadn't been considered outside of the original starting categories, such as 
length of song, diversity of artists, etc.

With the 2.0 version while it does introduce the reliability and confidence asssesment,   
currently it doesn't have a feedback loop to recursively update the behavior or offer the user
options to re-correct it in an agentic workflow method. It purely evaluates and offers reasons
to why the confidence in the results may be high or low depending on its diversity, adherence 
to the specified criteria, etc. Future updates may include agentic workflow methods to recorrect
behavior, adjust the temperature of the parameters and insertion of other profiles from the 
command line, as well as the ingesting of songs and scoring them with a RAG implementation to 
add to the CSV song list file.

## 9. Personal Reflection  

As mentioned in the prior steps, the limitations and biases haven't changed with the initial
implementation, as the current update to the work only improves upon the transparency of the 
confidence in the reliability and accuracy of the system in relation to the results. Currently
it has a low likelyhood to be abused or misused as the system is very self contained and
focused; there is no LLM plug-in; rather its a deterministic scoring system with the added
change of the post generation confidence/reliability harness to check the results if the user
chooses to. In terms of checking the reliability and results, I'm surprised it passes the tests
given for diversity, but I may need to add more to the list of songs as its still sparse as of 
the time of implementation. In terms of collaboration with AI, I used it as a springboard for
the shape of the work I can do and choose the recommendation or give suggestions to alter the 
reponse until it matches the expected outcome. The LLM gave helpful responses to critic if the 
requirements are met or what missing parts I haven't implemented, but when coming to code 
generation for the features, I often had to point it towards to the appropriate file or 
manually create the file as it tends to put the implementation all into existing files rather 
than a more modular approach in breaking up the system for readability. 