# Quiz
A program in which you take a quiz.

## How to Download and Run
Click the green button, then click 'Download ZIP.'
Extract the ZIP, then open the terminal in the
extracted folder. Run `py quiz.py` if on Windows,
or `python3 quiz.py` if on Linux.

## How to Play
At the start, you will be prompted
for which quiz you would like to
take. Then, it will start. There are
three different question types:
choice, bool, and manual. In a choice
question, you will be given a list of,
usually lettered, options to answer with.
Type in the letter that you think is the
correct answer. In a bool question, there
are only two options: yes, and no. If you
think it's yes, input 'yes,' 'y,' or 'true.'
If you think it's no, input 'no,' 'n,' or
'false.' In a manual question, you will
type the answer yourself. Type what you
think is correct.

## How to Add Custom Quizes
In the game's folder, there is a JSON file
named 'quiz_data.json.' Open it. Inside,
there is, of course, quiz data. The top-level
contains a JSON object of quizes: The key
is its name, and the value is its data.
Inside its data, there is a key named `questions`.
It contains a list of questions to be used in
the quiz. Each question is a JSON object. There are
currently three types of questions: choice, bool,
and manual. To set a question's type, add a key to
the object named `type`, and set the key to be
a string with the question type's name: `choice`,
`bool`, or `manual`. Choice questions have four keys:
`prompt`, `type` (the one we just used), `options`,
and `answer`. `prompt` is the question, such as
"What is 1 + 2?" or "How much money does John Skibidi
have?" `options` is an object: Its keys are the 'label'
for the option. It's what one would type to guess it, such as 'A,' 'B,' or 'C.'
Its values are the answers, like '2' to "What is 1 + 1?"
`answer` is the answer. In a choice question, it would be
the label of the correct choice; for example: 'A,' 'B,' 'C.'
Other question type are mostly similar. In a bool question,
there are only three keys: `prompt`, `type`, and `answer`.
`prompt` is the same as in a choice question. `anwser`,
instead of being the label to one of the options, is
the actual answer, but is a boolean. In a
manual question, there are also only three keys:
`prompt`, `type`, and `answer`. They are the same
as in a bool question, but instead of `anwser`
being a boolean, it's a string. That's it
currently.
