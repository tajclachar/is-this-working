# Wind Down - CS 5001 

**Wind Up**, A python command-line app I  run every nigth before. It walks me through a 5-minute check-in about how im feeling, medication taken, goals that were hit, and a journaling section. This information is fed to an AI coach which provides a plan.

The reason I'm building this is because I'm someone who can hyperfocus on goals but also quickly lose sight and move on. This check in will help keep goals in mind and not forget about them for months on end. The medication piece might sound random but is really important to me. Ever since I got diagnosed with ADHD, I've been very attentive to how the medication is affecting my overall mood. By collecting this data, it can see how my mood is affected hand in hand with how often the medication is being taken.

## Key Features
1. User is forced to name a feeling. Often times, I think we can get used to generalizing and user words lke "annoyed" but are you actually annoyed or do you feel overwhelmed, peeved, spent? Putting a name to an emotion is important
2. Checking if a medication is taken can be used to see how to aligns with mood and goals
3. Remind the user of goals while also making goals.
4. Report on the best parts of the day. I'm building this tool to be optimistic. As someone who is already hard enough on myself, I want this program to be encouraging and positive
5. Optional journal section where I can write anything and everything.
6. Future plan created through the use of AI
7. Weekly Report summarizing some of the weeks findings.

## Data Strucutres
1. Goal (Class) name, category, current streak, best streak
2. Medication (Class) name, dose, times per day
3. DailyEntry (Class) - date, emotion, meds taken, goals hit, wins, journal, AI plan
4. AICoach (Class) - sends The DailyEntry and returns a plan
5. EMOTIONS - (Nested dictionary) - holds all teh different emotions
6. entries (list) -  a list of al the DailyEntry objects
7. days_logged (set) - every day that the app is used

## AI Integration + Privacy
Seeing as though AI is changing the landscape of CS, I want to tyr implementing it and getting hands on experience. AICoach is going to be quite simple. It should create a prompt that wll be handed to Gemini using a free API key.

The program will also ensure that the user knows what information is being served to AI. Can opt in and out of sending journal entries.
 
Limitations: