# How I (Taj Clachar) Built this

## Overall Idea
1. Journal Options are goals, medications etc.
2. main.py will prompt use to provide information that will be 

## 11/19/26
#### Pre
The first thing I did was cheat e proposal and do a ton fo brainstorming so i could figure out what the design is going to be

#### Starting Small
I received soem amazing advice form both my TA and professor that I should start small and slowly build. Doing so, has and wil allow me to focus in on core concepts and gradually build out adn expand as things progress. With that being said...

First I created the class, Medication, which acts as blueprints for what a medication object should look like. Here I learned how the init method should be full of type checks, value checks, and cleaning, TVC. Now that the first component/class was *complete* its time to make the DayEntry class.

The DayEntry class is necessary because it logs the time that a entry is done. At the scale right now, its only logging a time that a dose was taken, but after adding more classes like Goals, Journal, etc, it will be able to log the time of everything... Svratch that. I'm walking back and makign sure that main works.

Next Steps:

## 11/21/26
Okay so to start small here are the next steps that I need to do.
The classes for medication and dainty have both been created. Heres the next steps.
1. Create storage.py
   1. The entries need to be thrown into a dictionary so they can be put into a JSON.
   2. Create a function that saves the entry into the file,
   3. Create another fiction that loads the file. This necessary because in the future once AI is being used, we will need to load the file in to then use it
   4. Add the loading file function and the saving file function back into main.py.
2. Ensure that the the output the user sees in main is aesthetic. Once this is done, the project is "complete" in its smaller most form.
3. Move on to creating the other components of the daily entry like Goals, Journal, and so on and so forth.

## 11/26/26
1. Get save_entries working. This is jsut saving the entry object into a file. Its saving the data.