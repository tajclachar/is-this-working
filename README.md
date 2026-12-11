# Is This Working? - Final Project Report

* Student Name: Taj Clachar
* Github Username: tajclachar
* Semester: Fall 2026
* Course: CS5001 - Intensive Foundations of Computer Science

> A command-line check-in that tracks both a user's mood while taking a medication so
> that at their next doctor's appointment they know, "is this working?"

![An Example Run of the Code](images/example_code_run.png)

## Description

Whether you have ADHD, high blood pressure, or seasonal allergies might be taking meditatio to ease with symptoms. But regardless of the symptoms, how is the medication affecting your emotional state? Often times, a doctor will prescribe some medication and have a 30-day or 6-month check-in; The doctor asks how you've been feeling but your stuck wondering you could possible know exactly how you were feeling the last 30 days. And even if you do have an answer, you might give a super vague answer like "im fine" which doesn't help progress treatment. I've been in this same exact spot and am building a solution.

Is This Working is a command line tool, built in Python. The program asks if you took a medication and which one specifically. In addition it asks how much energy and how pleasant the you are doing and then prompts you to choose a specific feeling. The program remembers each and every check-in you completed by saving it to a file so that you have a historical record. As for reporting, the program calculates your average mood on each medication against the days where no medication was taken. This allows you see if a medication is having a positive, negative, or neutral effect on your physical state.



## Key Features


**The importance of naming the feeling:** Russell's Circumplex Model of Affect uses two different attributes to place you in four quadrants. These two attributes are pleasantness and energy. On the surface, this just places a person in four vague categories, but whats more important is the specific feelings and emotions inside of each quadrant. I wanted the user to have the freedom to pick their pleasantness and emotion on a scale of 1-10 but then after, the user is forced to choose a more specific emotion that they resonate with. Personally, I've always found putting a name to a feeling to be a great first step in confronting it. I want this exact experience for the user.

**Are you feeling better or worse because of your medication?** In creating the report, it was important to me to show a split of the findings by medication and also when the user didn't take any medication. Doing so makes this not just a journal, but an analytical comparison tool.

**How is it being saved** Each entry is saved as a line in a JSON file and nothing gets overwritten.  and the data can be passed using different tools like Pandas or SQL.

**A program that can grow** Each of the entries has a timestamp attached to it thus, comparison by day, month, year, can be analyzed. In addition, by using JSON lines, the saved file can be used for a website, pandas, or SQL to name a few.  It was important for me to not export this data in a method that couldn't be used and expanded on. After trying a strict JSON file, I landed on JSON Lines which will help me continue to build this project and reach the "reach goals".



## Guide
How do we run your project? What should we do to see it in action? - Note this isn't installing, this is actual use of the project.. If it is a website, you can point towards the gui, use screenshots, etc talking about features.

In the current state, Is This Working is a command-line tool meaning it can be run straight from the terminal.

1. How to start an entry?
```bash
   python main.py
   ```
2. **Pick your medication or pick `None`**: The user will be shown a list of different of medications will be prompted to choose one until the user enters one that is contained in the list
3. **Rate your pleasantness and energy level**: Enter how pleasant you feel and how much energy you have on a scale from 1-10
4. **Select a feeling**: From the presented list of feelings, choose the one that resonantes most with you
5. **Read the report**: The report will show your average pleasantness level and energy level when you have taken each medication and when you have taken none at all.

```
(.venv) tajclachar@Tajs-MacBook-Pro-2 fa26-final-project-tajclachar % /Users/tajclachar/Documents/Courses/CS5001/fa2
6-final-project-tajclachar/.venv/bin/python /Users/tajclachar/Documents/Courses/CS5001/fa26-final-project-tajclachar
/main.py
Please choose from the following list of medications:
Adderall IR, Vyvanse, None
> None
How pleasant are you feeling on a scale of 1-10?
> 10
How much energy do you have on a scale of 1-10?
> 7
Which of these feelings do you resonate most with right now?
ecstatic, optimistic, loved
> optimistic


Here is your journal entry report!

Date: 2026-12-10 19:08:15.316367-05:00
You felt...
Pleasantness Level (1-10): 10
Energy Level (1-10): 7
Feeling... Optimistic


JSON file 'entries.jsonl' has been updated!

===== Is This Working? Report =====
Total check-ins: 13

Overall
  Pleasantness: 7.31
  Energy:       6.69

By medication
  Adderall IR (6 check-ins)
    Pleasantness: 7.17   Energy: 6.83
  No medication (5 check-ins)
    Pleasantness: 8.2   Energy: 6.8
  Vyvanse (2 check-ins)
    Pleasantness: 5.5   Energy: 6.0
>
```

## Installation Instructions

For this program to function, you will need ot have Python 3.10+. There isn't anything that my function is depended on but pytest, pycodestyle, and autopep8 are installed to a virtual environment for testing.

```bash
git clone https://github.com/neu-cs5001/fa26-final-project-tajclachar.git
cd fa26-final-project-tajclachar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Code Review
Go over key aspects of code in this section. Both link to the file, include snippets in this report (make sure to use the [coding blocks](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet#code)).  Grading wise, we are looking for that you understand your code and what you did.

This program was the first in which I split it into many different files. The reason I did is to ensure organization and also collaborativeness. In the real world, projects are being touched on by many people, and organized is something very easy and simply that can working with others, smooth and efficient. In addition, the structure of my layout makes it easy to find things. The reason I have certain functions are quite small is because I wanted to break things down as this is a smart practice in computer programming. For this project, I started small, only having Medication as a class and had a few print statements. Overtime, I was able to split functions into different files, add different classes and add different methods. Here are a few analysis of my code

#### Handing entries without a medication

```python
if entry.med_object is None:
    medication_info = {
        "medication_name": None,
        "dose": None,
        "dosage_unit": None,
        "times_per_day": None}
```

To have a baseline comparison, I made sure that the user could create entries without amedicaiton. Here, the medication object have to be converted into a dictionary because JSON can't save my direct object. I thought about using a placeholder like "N/A" instead of none but then I realized that doing so wouldn't allow for swift calculations in the future, making handling the data tougher downstream. I also, decided to keep `None` for each of the values in the dictionary to ensure that the shape was staying the same as the other medications, again, ensuring consistency.


#### Validation inside of each class
```python
# Value Check
if pleasantness_level > 10 or pleasantness_level < 1:
    raise ValueError("Please only input a value 1-10")
if energy_level > 10 or energy_level < 1:
    raise ValueError("Please only input a value 1-10")
quadrant = choose_quadrant(pleasantness_level, energy_level)
if chosen_feeling not in EMOTIONS[quadrant]:
    raise ValueError("Please choose a feeling that's from the list")
```

For each of the classes I created, I developed a sort of framework called TVC. This means, Type, Value and Clean. In each of the classes I wanted to make sure that I was validating the types of objects being passed in the class, the values were what they should be and that any values that needed cleaning were cleaned. In reference to the coed above, I raised a value error if the user didn't report an integer 1-10 because those are the bounds for the feelings quadrant. I also check if the the user choose a feeling thats in the exact quadrant they are in. If someone is high energy and high pleasantest, they should be reporting that they choose "sad". The reason I decided to do this validation inside the class itself is to ensure the objects that were being created are clean, thus decreasing the chance of an issue being caused upstream. Before the course, my code often assumed the user will input anything, but I've learned that defensive programming must be done.


#### Having the report use smaller functions as opposed to caclulating inside
```python
for med_name, med_entries in entries_by_medication(entries).items():
    if med_name is None:
        med_name = "No medication"
    pleasantness = average_level(med_entries, "pleasantness_level")
    energy = average_level(med_entries, "energy_level")

    report_list.append(f"  {med_name} ({len(med_entries)} check-ins)")
    report_list.append(
        f"    Pleasantness: {pleasantness}   Energy: {energy}")

final_report = "\n".join(report_list)
return final_report
```

One of the things I challenged myself to do is create functions that can be reused rather than hard coding. When I initially built report, I began by calculating the average levels individually and realized how messy the code was getting and that I could easily use a function to replicate the process in a cleaner and more efficient way. I also wanted to the project to be expandable. Initially, I hard coded in the two entries to what the report would look like but realized that if new medications were added, this would destroy testing and also cause the report to need to be restructured over and over again. By looping over the entries, The report is expandable with the amount of medications that are available. In addition, my intial instinct was to simply have report() end wuth a priunt statement, but I realized this would go against my desire to prioritize testing. Switching it to a return statement allows the values to easily tested in comparison. As for the medication names, I opted to have "No medication" as the label for entries lacking a medication as opposed to the None value that existed before.

| File | Job |
|---|---|
| [main.py](main.py) | Run the entire journal entry check-in |
| [models.py](models.py) | Holds `Medication`, `Emotion`, and `DayEntry` classes |
| [emotions.py](emotions.py) | Functions related to emotion and pleasantness |
| [medication.py](medication.py) | The medications taht the user can choose from |
| [prompts.py](prompts.py) | Prompting the user for inputs |
| [storage.py](storage.py) | Converting, saving, and loading journal entries |
| [stats.py](stats.py) | Averages, groups findings by medication and formatting the report |

### Major Challenges
Key aspects could include pieces that your struggled on and/or pieces that you are proud of and want to show off.

**Dictionaries or list:s** The shape of my output for the data changed quite a few times due to differences in how I wanted the data to look. At first, I was simply exporting a dictionary a medication and its attributes but then realized I needed to figure out a way to group it. I though about putting it in a list but then decided against this because I wanted to be able to key in the future. The direction I took was putting each object into its own dictionary within a dictionary. Here, I built a list with dictionaries inside. Lists are iterable and append in such a way that preserves order. The dictionaries inside currently have the date the entry was logged as well as the medication and emotion objects in the form of dictionaries. Moreover, this structure is vital for JSON Lines.

**Using else statements:** I encountered a bug in code in which the days where there were no medications were getting skipped. This was extremely frustrating as the ability to not enter a medication was is important to providing a baseline to the analysis and well as provide flexibility for the user in terms of completing journal entries. The error in my code was using an else statement that ignored the entries without medication bt thankfully due to my tests hat I created, this error was caught

**The domino effect:** One of the things I learned very early on is that making small changes can have a catastrophic effect. I changed the inputs and outputs of a few function switching dictionaries, to lists, to the objects, themselves which all had downstream effects needing me to change many parts of my program. What this taught me is that creating a system that can be built out long term is extremely import. In addition, I realized how important having proper docstings and notes were. Early on, I had a few moments where I couldn't figure out what the type was for my inputs and outputs. This forced me to learn the hard way that using type hints, and having thorough notes is indeed a proper practice for programmers.


**Organization:** Organizing the files int his project was particulary difficult for me because in the past, I have dealt with a few different files. I had a couple moments of not being able to find files and realizing that a file became messy and had unrelated code. Organizing my code opened my eyes to how my function was going to look on a larger scale and how I needed to be thinking long term about the editions and changes I was making.


## Example Runs

I recorded the terminal sessions buy using the script command. This is a command which saves everything that is show on the screen including the inputs that you typed.

```bash
script -q docs/example_run.txt python main.py
```

| File | What it shows |
|---|---|
| [docs/example_run.txt](docs/example_run.txt) | A typical nightly check in from start to finish, containing a chosen medication, emotion, feeling, entry and report |
| [docs/manual_input_tests.txt](docs/manual_input_tests.txt) | An example of a journal entry with bad inputs. A medication thats not on the list, numbers that aren't in the bounds, feelings that aren't in the correct quadrant. When a poor input was provided, the user was prompted until providing an adequate value |

![The rejecting invalid inputs from the user](images/bad_input.png)

## Testing

This project showed me the importance of tesing in the way that i caught my errors. I made extensive use of pytests for my differen modules as well as providing a few doctests. I also ran each file its on `if __name__ == "__main__":` while building so that I could test alongside building. Circling back to the domino-effect, testing helped me catch type errors while I changed the design of my program.

```bash
python -m pytest -v
```

| Test file | Tests | What it checks |
|---|---|---|
| [test_models.py](tests/test_models.py) | 19 | Each class rejects wrong types and out-of-range values |
| [test_emotions.py](tests/test_emotions.py) | 7 | Every combination of levels lands in the right quadrant |
| [test_stats.py](tests/test_stats.py) | 9 | Averages, grouping, and the report, including an empty journal |
| [test_storage.py](tests/test_storage.py) | 3 | Entries convert to dictionaries correctly, with and without medication |
| [test_medication.py](tests/test_medication.py) | 2 | The medication list's keys and display names |

![Pytests Results](images/pytests_results.png)

**Regression Tests:** Although I had tests upstream, its important to make them downstream as well. As described above, I wanted to handle certain domino-affect teests. This why I created `test_day_entry_no_medication` and `test_entry_to_dict_without_medication` which cover when an entry doesn't have a medication. Likewise I also created the test, `test_report_includes_no_medication_days` helped catch the `else` bug mentioned earlier in the report

**Manual Testing:** Certain functions were hared to test like prompts.py since the inputs are based off of inputs from the user. Because of this, which can be noted in, manual_input_tests.txt, I tried many different inputs to break my code. For instance trying numbers that were out of bounds and medications that weren't listed were my way of acting like an unpredictable user, forcing my self to program defensively.

**Style Testing:** A good programmer maintains style, not only to keep things organized but also to enable collaboration. Programming can be both a collaborative and solo field but its important to code with style thats allows for both. I used PEP8 with `pycodestyle *.py tests/*.py` and also used autopep8 to fix spacing. In addition, I fixed long lines by hand to ensure proper formatting.

## Missing Features / What's Next
I built this project, with the long term in mind, and this is only version 1.

**Class customization**
1. Medications can't be added or removed by the user
2. The user can't delete or edit an entry
3. The default time of an entry is when its entered meaning you can add an "old" entry but it will be "keyed" to the time it was entered
4. Adding the "manufacturer" attribute to the Medication class
5. Adding a class called "Goals" which would would be used to show the user their goal sand to remind them of them

**AI integration**
1. AI summary and recommendation of what the user should do for the next steps

**Expansion ast a command-line tool**
1. Creating a website/app that can prompt the usr with the same questions and deliver the same results

**Statistical Findings**
1. Show whether the averages are impactful
2. Show the most felt and least felt emotion by medication
3. Show the most felt and least felt feeling by medication
4. Break all findings down aggregated by different dates since each entry contains a date that isn't yet being utilized

## Final Reflection
Write at least a paragraph about your experience in this course. What did you learn? What do you need to do to learn more? Key takeaways? etc.

 Contrary to popular belief, programming isn't just about writing code especially. In today's age, AI can write an extensive piece and it can be easy to think that the job of a programmer is node but thats not quite true. Whats important for a programmer today is to understand the different parts and pieces of computer programming and ensuring sure you've error handling testing all these different pieces are actually what's going to make up the recipe that is going to be perfect fully functioning code in program before this course I wasn't that familiar with the testing and having air handling rather I would just write some code and kind of call it a day and I would put type in of course at the top, but I kind of just assume that the user would put in the right thing. I learned that this isn't as intuitive as it might be and that you definitely had to add these tests that you can make sure that a function properly functions in addition in today's age, especially with AI in which different programs can get hacked and found for bugs. It's important to make sure these errors are handled, especially in the sense where if memories being lying if memories lying in space that can be the exact manner in which a hacker infiltrate a software.


In todays today day and age, the job of a programmer is shifting. Its not just about knowing how to code but knowing how to test, handle bad input, and design systems. Now that AI can create extensive programs, its important to devolve a deep understanding of the space that not even AI can be an expert at. In the past I wrote code assuming the user would put in the correct value, but now I understand that we programmers need to defensively program, imaging that the user will ry as hard as possible to break our functions. Doing so, has allowed to gain a deeper understand of my code. Knowing the exact inputs that my code can take but more importantly *cant* take, has widen my scope in my coding experience.

In the future, I want to continue learning and deming ym kills in python but also broaden my tech stack. Next semester I'll be learning Java (maybe I'll make a minecraft mod) and C. I've gotten a head start and have begun learning these as well as C++ which certain jobs I'm looking at are using. Inn addition, I'm also inserted in HTML, Swift, and Javascript. Although, I know Python which is a high level language, the skills I've learned have started to develop the skill of learning a language and interpreting which is vital to learning other languages. I'm so excited for wham next.

One thing I took from this class is that learning is super easy when you enjoy what you are doing. In fact, it makes you excited learn, working way past your scheduled hours just because you want to get something done so badly. I have loved my time working on this project. Its a topic that means a lot to me and I've loved the process of seeing it get built out. In addition, It's been the perfect type of challenge. Instead of watching random youtube videos, I'm tackling situation head on and leaping over obstacles as they come. This type of meaningful work and project based learning is something that I will continue to seek out and pursue for the rest of my life.
