# Is this Working? - Final Project Report

* Student Name: Taj Clachar
* Github Username: tajclachar
* Semester: Fall 2026
* Course: CS5001 - Intensive Foundations of Computer Science

> A command-line check-in that tracks both a user's mood while taking a medication so
> that at their next doctor's appointment they know, "is this working?"


## Description

Whether you have ADHD, high blood pressure, or seasonal allergies might be taking meditatio to ease with symptoms. But regardless of the symptoms, how is the medication affecting your emotional state? Often times, a doctor will prescribe some medication and have a 30-day or 6-month check-in; The doctor asks how you've been feeling but your stuck wondering you could possible know exactly how you were feeling the last 30 days. And even if you do have an answer, you might give a super vague answer like "im fine" which doesn't help progress treatment. I've been in this same exact spot and am building a solution.

Is This Working is a command line tool, built in Python. The program asks if you took a medication and which one specifically. In addition it asks how much energy and how pleasant the you are doing and then prompts you to choose a specific feeling. The program remembers each and every check-in you completed by saving it to a file so that you have a historical record. As for reporting, the program calculates your average mood on each medication against the days where no medication was taken. This allows you see if a medication is having a positive, negative, or neutral effect on your physical state.



## Key Features


**The importance of naming the feeling: ** Russell's Circumplex Model of Affect uses two different attributes to place you in four quadrants. These two attributes are pleasantness and energy. On the surface, this just places a person in four vague categories, but whats more important is the specific feelings and emotions inside of each quadrant. I wanted the user to have the freedom to pick their pleasantness and emotion on a scale of 1-10 but then after, the user is forced to choose a more specific emotion that they resonate with. Personally, I've always found putting a name to a feeling to be a great first step in confronting it. I want this exact experience for the user.

**Are you feeling better or worse because of your medication? ** In creating the report, it was important to me to show a split of the findings by medication and also when the user didn't take any medication. Doing so makes this not just a journal, but an analytical comparison tool.

1. The date is tied to each entry from a user bus were able to actually figure out when they were feeling this way in the future as I continue to add onto this project, I'll be able to do things such as figure out when they are feeling during certain days during certain quarters during certain days of the week, this is all being tracks that even have an actual understanding of how medication is affecting you
2. The program forces the user to actually try to put a specific name to an emotion often times it could be easy to just say I'm feeling annoyed. I'm feeling bad but this the reason I asked you to give her values for feeling energy and pleasant so that I could put them inside of a quadrant and then ask for it to pick an emotion in that quadrant to be a little bit more specific than just saying something vague.


## Guide
How do we run your project? What should we do to see it in action? - Note this isn't installing, this is actual use of the project.. If it is a website, you can point towards the gui, use screenshots, etc talking about features.

At the moment the waiter on this project is by using the command line and running it after doing so you'll be prompted with a few different questions such as did you take a medication and list them and also list none if you actually didn't take one then it'll also ask you how you're feeling on a pleasant and energy level on a scale of one to 10 doing so allow you to be presented with a different options. You can actually choose a feeling that more so associated with that your Feeling.

## Installation Instructions
If we wanted to run this project locally, what would we need to do?  If we need to get API key's include that information, and also command line startup commands to execute the project. If you have a lot of dependencies, you can also include a requirements.txt file, but make sure to include that we need to run `pip install -r requirements.txt` or something similar.

First

## Code Review
Go over key aspects of code in this section. Both link to the file, include snippets in this report (make sure to use the [coding blocks](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet#code)).  Grading wise, we are looking for that you understand your code and what you did.

### Major Challenges
Key aspects could include pieces that your struggled on and/or pieces that you are proud of and want to show off.

1. Choosing between lists and dictionaries
2. Deciding where to hard code values
3. Adding attirbutes to classes -> domino effect
4. sectioning the code and having everything be in its own respective file
5. Making the report look aesrhetic


## Example Runs
Explain how you documented running the project, and what we need to look for in your repository (text output from the project, small videos, links to videos on youtube of you running it, etc)

## Testing
How did you test your code? What did you do to make sure your code was correct? If you wrote unit tests, you can link to them here. If you did run tests, make sure you document them as text files, and include them in your submission.

I ran unit test as well as having dock test and one things that I made sure I did is underneath that most of my code. You'll see the block that see if__name it was_main that's something that I did often times so I could keep testing my code as I went o one thing that was really good though, which I didn't realize that the start was how important test files are because the test files ended up creating whenever I would make her change. I would have a domino effect. I actually would see those errors in real time so that was a really important thing that I'm definitely gonna keep doing i.

> _Make it easy for us to know you *ran the project* and *tested the project* before you submitted this report!_


## Missing Features / What's Next
Focus on what you didn't get to do, and what you would do if you had more time, or things you would implement in the future.
1. Medications can't be added or removed by the user
2. The user can't delete or edit an entry
3. The default time of an entry is when its entered meaning you can add an "old" entry but it will be "keyed" to the time it was entered
4. AI summary and recommendation of what the user should do for the next steps
5. Creating a website/app that can prompt the usr with the same questions and deliver the same results
6. Adding the "manufacturer" attribute to the Medication class
7. Adding a class called "Goals" which would would be used to show the user their goal sand to remind them of them

## Final Reflection
Write at least a paragraph about your experience in this course. What did you learn? What do you need to do to learn more? Key takeaways? etc.

 Programming isn't just about writing code and it doesn't matter even in today's age that AI can actually write a lot of it important as a programmer should actually know what you were working on what's doing the different parts and pieces of it and addition to that it's not only good to write code that works. It's really important to make sure you've ever handling testing all these different pieces are actually what's going to make up the recipe that is going to be perfect fully functioning code in program before this course I wasn't that familiar with the testing and having air handling rather I would just write some code and kind of call it a day and I would put type in of course at the top, but I kind of just assume that the user would put in the right thing. I learned that this isn't as intuitive as it might be and that you definitely had to add these tests that you can make sure that a function properly functions in addition in today's age, especially with AI in which different programs can get hacked and found for bugs. It's important to make sure these errors are handled, especially in the sense where if memories being lying if memories lying in space that can be the exact manner in which a hacker infiltrate a software.

  To learn more I definitely want to keep learning different languages and seeing exactly what works for me and what I enjoy most I know that python is a high-level language so this one's a little bit more intuitive and easier to understanding and then following semester, I'll be learning Job and see and even a company. I'm looking at wants to use C++ and even on myself I enjoy I've always enjoyed graphic design so I thought maybe I would like HTML maybe I wanna look into maybe Swift or JavaScript

  One thing that I learn from this class which I'm gonna keep on taking on with me forever is working on projects that are interesting. Will keep me interested in programming with the knowledge sex that we did. I ensure that I actually did something that was interesting to me so I wasn't just kind of doing some random coat and getting inspiration for some random website even with this project I've been super busy, but I've also been so excited to work on this project that even though hours and hours and hours are coming out of my day, just me sitting on my computer taken away I've actually been enjoying it a lot and I've been learning so much about different parts of programming.