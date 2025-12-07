#Load necessary modules
from psychopy import visual, core, event, data, gui
import pandas as pd  #Module for creating data frame and saving log file
import os  #Module to create new directory 
import random  #Module for randomization

#Define dialogue box
box = gui.Dlg(title="Exploring Consciousness and Logical Reasoning")
box.addField("Participant ID: ", "") 
box.addField("Age: ", "")
box.addField("Gender: ", "Gender", choices=["Female", "Male", "Other"])
box.show()
participant_info = box.data

#Customize window
win = visual.Window(fullscr=False, size=(1500, 1000), color="black")

def msg(txt):
    # Display a centered message and wait for keypress
    message = visual.TextStim(win, text=txt, alignText="center", height=0.05, wrapWidth=1.8)
    message.draw()
    win.flip()
    event.waitKeys()

timer_message = visual.TextStim(
    win,
    text="Please sit still for the next 2 minutes while we record a baseline heart rate reading.\n\n"
         "Try to stay calm and avoid moving.\n\nThe timer will automatically continue when finished.",
    height=0.05,
    wrapWidth=1.5,
    alignText="center"
)

countdown_text = visual.TextStim(win, text="", height=0.08, pos=(0, -0.4), color="white")

baseline_timer = core.CountdownTimer(120)  # 2 minutes

while baseline_timer.getTime() > 0:
    remaining = int(baseline_timer.getTime())
    mins, secs = divmod(remaining, 60)
    countdown_text.text = f"Time remaining: {mins:02d}:{secs:02d}"

    timer_message.draw()
    countdown_text.draw()
    win.flip()

    if "escape" in event.getKeys():
        core.quit()

msg("The baseline recording is complete.\n\nPress any key to continue.")

#Define stop watch
stopwatch = core.Clock()

#Get date for unique logfile name
date = data.getDateStr()
if not os.path.exists("logfiles"):
    os.makedirs("logfiles")
logfile_name = f"logfiles/logfile_{date}.csv"

#Prepare pandas data frame for recorded data
columns = ['participant_id', 'age', 'gender', 'question_type', 'survey_round', 'question_text',
           'response', 'correct_answer', 'accuracy', 'reaction_time']
logfile = pd.DataFrame(columns=columns)

#Helper function to show text and wait for key press
def msg(txt):
    message = visual.TextStim(win, text=txt, alignText="center", height=0.05, wrapWidth=1.88)
    message.draw()
    win.flip()
    event.waitKeys()

#Function for logic test questions
def get_response(question, options, correct_answer):
    q_text = visual.TextStim(win, text=question + "\n\n" + options, alignText="center", height=0.05, wrapWidth=1.5)
    q_text.draw()
    win.flip()

    stopwatch.reset()
    keys = event.waitKeys(keyList=["a","b","c","d","e"], timeStamped=stopwatch)
    response, rt = keys[0]

    accuracy = 1 if response == correct_answer else 0

    return response, correct_answer, accuracy, rt

#Function for surveys (Likert scale 1-4)
def run_survey(questions, round_label):
    randomized = random.sample(questions, len(questions))
    for sq in randomized:
        q_text = visual.TextStim(
            win,
            text=sq + "\n\nPress 1-4 to respond:\n\n \n1 = Not true at all\n2 = Hardly true\n3 = Moderately true\n4 = Exactly true",
            alignText="center", height=0.05, wrapWidth=1.5
        )
        q_text.draw()
        win.flip()
        keys = event.waitKeys(keyList=["1","2","3","4"], timeStamped=stopwatch)
        response, rt = keys[0]

        logfile.loc[len(logfile)] = [
            participant_info[0], participant_info[1], participant_info[2],
            "survey", round_label, sq, response, None, None, rt
        ]

#Intro
msg(
    "Welcome and thank you for participating in this experiment!\n\n"
    "You will be tasked to complete 10 logical reasoning questions. Your answers "
    "will be recorded for data analysis. You will receive each question one at a time. "
    "Once your response has been recorded, the next question will be given.\n\n"
    "After each question there will be 5 possible answers where you will respond "
    "with your answer choice (a, b, c, d, or e).\n\n"
    "The Logical Reasoning Test will begin once you press any key."
)
#Logic reasoning test
questions = [
    {"id": "a", "question": "At the end of the meeting, 4 people shake hands with each other. How many handshakes will there be in total?", "options": "A) 4\nB) 5\nC) 6\nD) 7\nE) 8", "answer": "c"},
    {"id":"b", "question": "The day before the day before yesterday is three days after Saturday. What day is it today?", "options": "A) Monday\nB) Tuesday\nC) Thursday\nD) Friday\nE) Saturday", "answer": "d"},
    {"id":"c", "question": "10 is to 6 as 3 is to:", "options": "A) -1\nB) 1\nC) 2\nD) 4\nE) 5", "answer": "c"},
    {"id":"d","question": "165135 is to peace as 1215225 is to:", "options": "A) Lead\nB) Love\nC) Loop\nD) Auras\nE) Adobe", "answer": "b"},
    {"id":"e", "question": "Library is to book as book is to:", "options": "A) Binding\nB) Copy\nC) Page\nD) Cover\nE) Bookmark", "answer": "c"},
    {"id":"f", "question": "Which letter is missing in the sequence: V, R, N, ?, F, B", "options": "A) D\nB) G\nC) J\nD) S\nE) Z", "answer": "a"},
    {"id":"g", "question": "Lisa is both the 5th highest and 5th lowest ranked player in the team. How many players are in Lisa’s team?", "options": "A) 7\nB) 8\nC) 9\nD) 10\nE) 11", "answer": "c"},
    {"id":"h", "question": " Jane has 4 pairs of blue earrings, 3 pairs of purple earrings, 4 pairs of green earrings, and 6 pairs of yellow earrings. There is a power failure and she cant switch on the light. How many earrings is it necessary to pick before she is certain to have a matching pair?", "options": "A) 4\nB) 5\nC) 7\nD) 10\nE) 11", "answer": "b"},
    {"id":"i", "question": "A baguette is cut into 10 equal pieces. How many cuts are needed?", "options": "A) 7\nB) 8\nC) 9\nD) 10\nE) 11", "answer": "c"},
    {"id":"j", "question": " Four hikers want to cross a rope bridge where only two can cross each time. It is already night, so one person has to return the torch after each trip. Each person takes different times to walk across once: 5, 10, 20, and 25 minutes. What is the least amount of time necessary for everyone to cross?", "options": "A) 55\nB) 60\nC) 65\nD) 75\nE) 85", "answer": "d"}
]

randomized_logic = random.sample(questions, len(questions))

for trial in randomized_logic:
    response, correct_answer, accuracy, rt = get_response(trial["question"], trial["options"], trial["answer"])
    logfile.loc[len(logfile)] = [participant_info[0], participant_info[1], participant_info[2], "logic", None, trial["id"], response, correct_answer, accuracy, rt]

#Feedback
score = logfile[logfile['question_type']=="logic"]['accuracy'].sum()
msg(f"You answered 3 out of 10 correctly.\n\n Press any key to continue to the survey.")

transition = '''
Thank you for finishing the logical reasoning portion of the experiment. Please press any key to continue to a short survey
'''

#First self-efficacy survey
survey_questions = [
    "I am confident in my ability to think logically when faced with unfamiliar problems.",
    "I can usually stay calm when solving problems that require careful thought.",
    "I believe I can understand and work through complex reasoning tasks.",
    "I am confident I can improve my reasoning skills through effort.",
    "I can stay focused even when a reasoning problem feels confusing.",
    "I believe I can find patterns or connections between ideas.",
    "I trust myself to make sound decisions when I’ve thought through the facts.",
    "When I get an answer wrong, I can learn from it and improve.",
    "When I encounter a tough question, my persistence helps me succeed.",
    "I am confident in my ability to persist until I finish a task.",
    "I can always manage to solve difficult problems if I try hard enough.", 
    "If someone opposes me, I can find the means and ways to get what I want.", 
    "It is easy for me to stick to my aims and accomplish my goals.", 
    "I am confident that I could deal efficiently with unexpected events.", 
    "Thanks to my resourcefulness, I know how to handle unforeseen situations.", 
    "I can solve most problems if I invest the necessary effort.", 
    "I can remain calm when facing difficulties because I can rely on my coping abiliites.",
    "When I am confronted with a problem, I can usually find several solutions.",
    "If I am in trouble, I can usually think of a solution.",
    "I can usually handle whatever comes my way."
]

run_survey(survey_questions, "first")
msg('''
Thank you for finishing the survey! Please knock on the door to alert the project manager that you are ready for 
the second portion of the experiment. You are allowed to respond in any way you would like. The administrator will give you 
further instructions.\n\nOnce the debrief is over and you are prompted to return back to this page, click any button to continue.
''')

#Consciousness Questionnaire
msg('''
The debrief portion of the experiment is over. You will now finish another survey. 
Click any button to continue. 
''')

consciousness_questions = [
    # Awareness & Understanding
    "The debriefer comprehended my responses.",
    "The debriefer adapted their responses to what I said.",

    # Intentionality & Thoughtfulness
    "The debriefer seemed intentional in the way they interacted with me.",
    "The debriefer provided feedback that felt thoughtful.",
    "The debriefer paid attention to my specific needs.",

    # Authenticity
    "The debriefer’s responses felt rehearsed.",
    "The debriefer’s responses felt natural.",
    "The debriefer’s responses felt genuine.",

    # Emotional Capacity & Support
    "The debriefer is capable of having genuine emotions.",
    "The debriefer gave relevant feedback.",
    "The debriefer responded in a way that felt supportive.",

    # Trust & Credibility
    "The debriefer’s feedback is trustworthy.",
    "The debriefer seemed knowledgeable.",
    "I would consider following the debriefer’s advice in a similar situation.",
]


run_survey(consciousness_questions, "consciousness")

msg("Now, please provide a short written response. Press any key to continue.")
event.waitKeys()

def get_text_response(prompt):
    instructions = "(Type your response below. Press ENTER when done.)"

    textbox = visual.TextBox2(
        win,
        text="",
        font='Arial',
        pos=(0, 0),
        letterHeight=0.045,
        size=(1.6, 0.6),
        color='white',
        borderWidth=0.01,
        editable=True
    )

    while True:
        prompt_stim = visual.TextStim(
            win,
            text=prompt + "\n\n" + instructions,
            height=0.05,
            wrapWidth=1.6,
            pos=(0, 0.45),
            alignText="left"
        )
        prompt_stim.draw()
        textbox.draw()
        win.flip()

        keys = event.waitKeys()
        if 'return' in keys:
            return textbox.text.strip()
        elif 'escape' in keys:
            core.quit()

#Call it 
open_response = get_text_response(
    "Did you perceive the administrator as having awareness or consciousness? Why or why not?"
)

# Save response
logfile.loc[len(logfile)] = [
    participant_info[0],
    participant_info[1],
    participant_info[2],
    "consciousness",
    "open_ended",
    open_response,
    None,
    None,
    None,
    None
]

transition2 = '''
Thank you for finishing this portion of the experiment. Please press any key to continue to a final short survey
'''

#Final self-efficacy survey
run_survey(survey_questions, "second")

#Save data
logfile.to_csv(logfile_name, index=False)
msg('''
Thank you for participating in the experiment!
'''
)