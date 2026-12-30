# Is This Working?

> A web-app that tracks a user's mood while taking a medication so
> that at their next doctor's appointment they know, "Is this working?"

*Started as my final project for CS5001 at Northeastern (Fall 2026). I'm now continuing to build it.*

**[Try the live app](https://is-this-working.streamlit.app/)** and click "Try the demo" to see a year of made-up check-ins. If the app is asleep, wake it up and give it a minute.

<img src="images/demo.gif" alt="Demo of a check-in and the report" width="700">

## Description

Whether you have ADHD, high blood pressure, or seasonal allergies, you might be taking medication to ease your symptoms. But regardless of the symptoms, how is the medication affecting your emotional state? Oftentimes, a doctor will prescribe some medication and have a 30-day or 6-month check-in; the doctor asks how you've been feeling but you're stuck wondering how you could possibly know exactly how you were feeling over the last 30 days. And even if you do have an answer, you might give a super vague answer like "I'm fine," which doesn't help progress treatment. I've been in this same exact spot and am building a solution.

Is This Working? is a web app tool built in Python. The program asks if you took a medication and which one specifically. In addition, it asks how much energy you have and how pleasant you feel, and then prompts you to choose a specific feeling. The program remembers each and every check-in you completed by saving it to a file so that you have a historical record. As for reporting, the program calculates your average mood on each medication against the days where no medication was taken. This allows you to see if a medication is having a positive, negative, or neutral effect on your emotional state.



## Key Features

**The importance of naming the feeling:** Russell's Circumplex Model of Affect uses two different attributes to place you in four quadrants. These two attributes are pleasantness and energy. On the surface, this just places a person in four vague categories, but what's more important is the specific feelings and emotions inside of each quadrant. I wanted the user to have the freedom to pick their pleasantness and energy on a scale of 1-10, but afterward, the user is forced to choose a more specific emotion that they resonate with. Personally, I've always found putting a name to a feeling to be a great first step in confronting it. I want this exact experience for the user.

**Are you feeling better or worse because of your medication?** In creating the report, it was important to me to show a split of the findings by medication and also when the user didn't take any medication. Doing so makes this not just a journal but an analytical comparison tool.

**How is it being saved:** Each entry is saved as its own line in a JSON Lines file, so nothing gets overwritten, and the data can be parsed using different tools like Pandas or SQL.

**A program that can grow:** Each of the entries has a timestamp attached to it, so comparisons by day, month, or year can be analyzed. In addition, by using JSON Lines, the saved file can be used for a website, pandas, or SQL, to name a few. It was important for me to not export this data in a method that couldn't be used and expanded on. After trying a strict JSON file, I landed on JSON Lines, which will help me continue to build this project and reach the "reach goals".



## Guide

1. **How to start an entry?**
   ```bash
   python main.py
   ```
2. **Pick your medication or pick `None`:** The user will be shown a list of medications and will be prompted to choose one until the user enters one that is contained in the list.
3. **Rate your pleasantness and energy level:** Enter how pleasant you feel and how much energy you have on a scale from 1-10.
4. **Select a feeling:** From the presented list of feelings, choose the one that resonates most with you.
5. **Read the report:** The report will show your average pleasantness level and energy level when you have taken each medication and when you have taken none at all.

```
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
```

## Installation Instructions

For this program to function, you will need Python 3.12+. The check-in itself only uses the Python standard library. The analysis uses pandas and DuckDB, and pytest, pycodestyle, and autopep8 are used for testing. Everything installs from `requirements.txt` into a virtual environment.

```bash
git clone https://github.com/tajclachar/is-this-working.git
cd is-this-working
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Code Review

This program was the first in which I split it into many different files. I did this to ensure organization and also collaboration. In the real world, projects are touched by many people, and organization makes working with others smooth and efficient. In addition, the structure of my layout makes it easy to find things. Some functions are quite small because I wanted to break things down, as this is a smart practice in computer programming. For this project, I started small, with only Medication as a class and a few print statements. Over time, I was able to split functions into different files, add different classes, and add different methods. Here is an analysis of a few key pieces.


| File                                                               | Job                                                               |
| ------------------------------------------------------------------ | ----------------------------------------------------------------- |
| [main.py](main.py)                                                 | Run the entire journal entry check-in                             |
| [models.py](models.py)                                             | Holds `Medication`, `Emotion`, and `DayEntry` classes             |
| [emotions.py](emotions.py)                                         | Functions related to emotion and pleasantness                     |
| [medication.py](medication.py)                                     | The medications that the user can choose from                     |
| [prompts.py](prompts.py)                                           | Prompting the user for inputs                                     |
| [storage.py](storage.py)                                           | Converting, saving, and loading journal entries                   |
| [stats.py](stats.py)                                               | Averages, groups findings by medication and formatting the report |
| [analysis.py](analysis.py)                                         | Analyzes the journal with pandas and SQL (DuckDB)                 |
| [scripts/generate_sample_data.py](scripts/generate_sample_data.py) | Generates a year of fake check-ins for analysis and demos         |
| [data/sample_entries.jsonl](data/sample_entries.jsonl)             | The fake sample journal (no real data)                            |

#### Handling entries without a medication

Code found in -> [storage.py](storage.py)

```python
if entry.med_object is None:
    medication_info = {
        "medication_name": None,
        "dose": None,
        "dosage_unit": None,
        "times_per_day": None}
```

To have a baseline comparison, I made sure that the user could create entries without a medication. Here, the medication object has to be converted into a dictionary because JSON can't save my direct object. I thought about using a placeholder like "N/A" instead of `None`, but then I realized that doing so wouldn't allow for swift calculations in the future, making handling the data tougher downstream. I also decided to keep `None` for each of the values in the dictionary to ensure that the shape stayed the same as the other medications, again ensuring consistency.



#### Validation inside of each class

Code found in -> [models.py](models.py)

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

For each of the classes I created, I developed a sort of framework called TVC. It stands for Type, Value, and Clean. In each of the classes, I wanted to make sure that I was validating the types of objects being passed into the class, that the values were what they should be, and that any values that needed cleaning were cleaned. In reference to the code above, I raised a ValueError if the user didn't report an integer 1-10 because those are the bounds for the feelings quadrant. I also check if the user chose a feeling that's in the exact quadrant they are in. If someone is high in energy and high in pleasantness, they can't choose "sad". The reason I decided to do this validation inside the class itself is to ensure the objects being created are clean, thus decreasing the chance of an issue being caused downstream. Before the course, my code often assumed the user would input the correct thing, but I've learned that defensive programming must be done.


#### Having the report use smaller functions as opposed to calculating inside

Code found in -> [stats.py](stats.py)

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

One of the things I challenged myself to do is create functions that can be reused rather than hard coding. When I initially built `report()`, I began by calculating the average levels individually and realized how messy the code was getting and that I could easily use a function to replicate the process in a cleaner and more efficient way. I also wanted the project to be expandable. Initially, I hard-coded the two medications into what the report would look like, but I realized that if new medications were added, this would destroy testing and also cause the report to need to be restructured over and over again. By looping over the entries, the report is expandable with the number of medications that are available. In addition, my initial instinct was to simply have `report()` end with a print statement, but I realized this would go against my desire to prioritize testing. Switching it to a return statement allows the values to be easily tested in comparison. As for the medication names, I opted to have "No medication" as the label for entries lacking a medication as opposed to the `None` value that existed before.


### Major Challenges

**Dictionaries or lists:** The shape of my output for the data changed quite a few times due to differences in how I wanted the data to look. At first, I was simply exporting a dictionary of a medication and its attributes, but then I realized I needed to figure out a way to group it. For singular entries, I thought about putting each entry in a list but decided against this because I wanted to be able to use keys in the future. The direction I took was putting each entry into a dictionary that contains two smaller dictionaries (medication and emotion) and the date it was logged. As for the entire journal, I took a slightly different approach. `load_entries()` loads all of the entries as dictionaries inside of a list. Lists are iterable and append in such a way that preserves order. This matters in terms of preserving a timeline, looping through the journal in order, and letting it grow in order. Moreover, this structure is vital for JSON Lines because it allows each entry to get saved to its own line. This makes adding a new entry very simple since it simply adds a line to the file. This taught me a valuable lesson about planning the shape of data before building.

**Using else statements:** I encountered a bug in my code in which the days with no medication were getting skipped. This was extremely frustrating, as the ability to not enter a medication is important for providing a baseline to the analysis as well as providing flexibility for the user in terms of completing journal entries. The error in my code was using an else statement that ignored the entries without medication, but thankfully this error was caught by a test I created, `test_report_includes_no_medication_days`.

**The domino effect:** One of the things I learned very early on is that making small changes can have a catastrophic effect. I changed the inputs and outputs of a few functions, switching between dictionaries, lists, and the objects themselves. These changes had downstream effects that required me to change many parts of my program. What this taught me is that creating a system that can be built out long term is extremely important. In addition, I realized how important having proper docstrings and notes was. Early on, I had a few moments where I couldn't figure out what the type was for my inputs and outputs. This forced me to learn the hard way that using type hints and having thorough notes is indeed a proper practice for programmers.

**Guard clauses:** While making changes to my program to account for errors with the jsonl file, I forgot a `not` in my program that caused entries to be missed. In my original project, I didn't consider the possibility that the json file may be corrupted and wanted to safeguard against that. In doing so, I forgot to flip `if line.strip()` to `if not line.strip()`, and it silently loaded 0 entries. A manual check caught it, so I added a test to catch it permanently.

**Organization:** Organizing the files in this project was particularly difficult for me because in the past, I had only dealt with a few different files. I had a couple of moments of not being able to find files and realizing that a file became messy and had unrelated code. Organizing my code opened my eyes to how my program was going to look on a larger scale and how I needed to be thinking long term about the additions and changes I was making.


## Example Runs

I recorded the terminal sessions by using the `script` command. This is a command which saves everything that is shown on the screen, including the inputs that you typed.

```bash
script -q docs/example_run.txt python main.py
```

| File                                                       | What it shows                                                                                                                                                                                                                                                |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [docs/example_run.txt](docs/example_run.txt)               | A typical nightly check-in from start to finish, containing a chosen medication, emotion, feeling, entry, and report                                                                                                                                         |
| [docs/manual_input_tests.txt](docs/manual_input_tests.txt) | An example of a journal entry with bad inputs. A medication that's not on the list, numbers that aren't in the bounds, feelings that aren't in the correct quadrant. When a poor input was provided, the user was prompted until providing an adequate value |

![The program rejecting invalid inputs from the user](images/bad_input.png)

## Analyzing the Journal with pandas and SQL

I chose JSON Lines so the journal could be analyzed with tools like pandas and SQL. `analysis.py` proves that by answering the same question both ways: how do pleasantness and energy compare across medications?

```bash
python -m scripts.generate_sample_data   # creates a year of fake check-ins
python analysis.py
```

**pandas:** `load_entries()` reads the file (skipping any corrupted lines), `json_normalize` flattens the nested medication and emotion dictionaries into columns, and `groupby().agg()` calculates the averages.

**SQL (DuckDB):** DuckDB queries the `.jsonl` file directly, with no import step, reaching into the nested data with `emotion.pleasantness_level`.

Things I learned building it:
- **Time zones:** converting timestamps to UTC turned a 9 PM check-in into 2 AM the next day, which put the last night of each month into the wrong month. I normalize to UTC and then convert back to local time before grouping.
- **Rounding:** pandas and DuckDB disagreed on one average (7.02 vs. 7.03). The true value was 7.025: pandas rounds a trailing 5 to the even digit, while DuckDB rounds it up.

All sample data is generated and fake. Each fake entry is built through the same classes and validation as a real check-in.

## Testing

This project showed me the importance of testing in the way that I caught my errors. I made extensive use of pytest for my different modules as well as providing a few doctests. I also ran each file on its own with `if __name__ == "__main__":` while building so that I could test alongside building. Circling back to the domino effect, testing helped me catch type errors while I changed the design of my program.

```bash
python -m pytest -v
```

| Test file                                      | Tests | What it checks                                                                                   |
| ---------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------ |
| [test_models.py](tests/test_models.py)         | 19    | Each class rejects wrong types and out-of-range values                                           |
| [test_emotions.py](tests/test_emotions.py)     | 7     | Every combination of levels lands in the right quadrant                                          |
| [test_stats.py](tests/test_stats.py)           | 9     | Averages, grouping, and the report, including an empty journal                                   |
| [test_storage.py](tests/test_storage.py)       | 5     | Entries convert to dictionaries correctly, and loading handles corrupted lines and missing files |
| [test_medication.py](tests/test_medication.py) | 2     | The medication list's keys and display names                                                     |

![All 40 tests passing](images/pytests_results.png)

Full results: [docs/test_results.txt](docs/test_results.txt)

**Regression Tests:** It's important to have regression tests which catch and find bugs so that they don't cause disruption. As described above, I wanted to handle certain domino-effect bugs. This is why I created `test_day_entry_no_medication` and `test_entry_to_dict_without_medication`, which cover when an entry doesn't have a medication. Likewise, `test_report_includes_no_medication_days` helped catch the `else` bug mentioned earlier in the report.

**Manual Testing:** Certain functions, like those in `prompts.py`, were hard to test since the inputs are based off of inputs from the user. Because of this, as shown in `manual_input_tests.txt`, I tried many different inputs to break my code. For instance, trying numbers that were out of bounds and medications that weren't listed were my way of acting like an unpredictable user, forcing myself to program defensively.

**Style Testing:** A good programmer maintains style, not only to keep things organized but also to enable collaboration. Programming can be both a collaborative and solo field, but it's important to code with a style that allows for both. I checked my code against PEP 8 with `pycodestyle` and also used autopep8 to fix spacing. It now reports 0 warnings. In addition, I fixed long lines by hand to ensure proper formatting.

## Missing Features / What's Next
I built this project with the long term in mind, and this is only the start.

**User Control**
1. Medications can't be added or removed by the user
2. The user can't delete or edit an entry
3. The default time of an entry is when it's entered, meaning you can add an "old" entry but it will be "keyed" to the time it was entered

**Class customization**
1. Adding the "manufacturer" attribute to the Medication class
2. Adding a class called "Goals" which would be used to show the user their goals and to remind them of them

**AI integration**
1. AI summary and recommendation of what the user should do for the next steps


**Statistical Findings**
1. Show whether the averages are impactful
2. Show the most felt and least felt quadrant by medication
3. Show the most felt and least felt feeling by medication
4. Break all findings down aggregated by different dates since each entry contains a date that isn't yet being utilized

## How I Use AI on This Project

The original version of this project was written by me, by hand, for CS5001. As I keep building it, I use Claude Code the way I'd use a senior teammate: to explain concepts, review my code, and speed up boilerplate. I don't ship code I can't explain.

**Built by me**
- The entire original program: every class, the TVC validation, storage, stats, prompts, and the 40 original tests
- The data design (nested entries in JSON Lines)
- The SQL query in `analysis.py`

**Built by me with AI guidance** (Claude Code explained and reviewed; I wrote, ran, and debugged)
- Skipping corrupted lines in `load_entries()` and the tests for it
- The pandas analysis in `analysis.py`

**Generated by AI and reviewed by me**
- `scripts/generate_sample_data.py`, the fake data generator

From here on, commits made with AI help are marked in their messages.

## Final Reflection

In today's day and age, the job of a programmer is shifting. It's not just about knowing how to code but knowing how to test, handle bad input, and design systems. Now that AI can create extensive programs, it's important to develop a deep understanding of the space that not even AI can be an expert at. In the past, I wrote code assuming the user would put in the correct value, but now I understand that we programmers need to defensively program, imagining that the user will try as hard as possible to break our functions. Doing so has allowed me to gain a deeper understanding of my code. Knowing the exact inputs that my code can take, but more importantly *can't* take, has widened my scope in my coding experience.

In the future, I want to continue learning and deepening my skills in Python but also broaden my tech stack. Next semester I'll be learning Java (maybe I'll make a Minecraft mod) and C. I've gotten a head start and have begun learning these as well as C++, which certain jobs I'm looking at are using. In addition, I'm also interested in HTML, Swift, and JavaScript. Although I know Python, which is a high-level language, the skills I've learned have started to develop the skill of learning and interpreting a language, which is vital to learning other languages. I'm so excited for what's next.

One thing I took from this class is that learning is super easy when you enjoy what you are doing. In fact, it makes you excited to learn, working way past your scheduled hours just because you want to get something done so badly. I have loved my time working on this project. It's a topic that means a lot to me and I've loved the process of seeing it get built out. In addition, it's been the perfect type of challenge. Instead of watching random YouTube videos, I'm tackling situations head-on and leaping over obstacles as they come. This type of meaningful work and project-based learning is something that I will continue to seek out and pursue for the rest of my life.
