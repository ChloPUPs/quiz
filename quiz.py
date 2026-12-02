from abc import abstractmethod, ABC

QUIZ_FILE_PATH = "./quiz_data.json"


class Question(ABC):
    def __init__(self, prompt: str) -> None:
        self.prompt: str = prompt

    @abstractmethod
    def is_correct(self, guess: str) -> bool:
        raise NotImplementedError()


class ChoiceQuestion(Question):
    def __init__(self, prompt: str, options: dict[str, str], answer: str) -> None:
        super().__init__(prompt)
        self.options: dict[str, str] = options
        self.answer: str = answer

    def is_correct(self, guess: str) -> bool:
        return guess.lower() == self.answer.lower()

    def display_answer_choices(self) -> None:
        choices = self.options

        output = ""
        for choice, label in choices.items():
            output += f"{choice}: {label}  "

        output = output.strip()

        print(output)


class BoolQuestion(Question):
    def __init__(self, prompt: str, answer: bool) -> None:
        super().__init__(prompt)
        self.answer: bool = answer

    def is_correct(self, guess: str) -> bool:
        match guess.lower():
            case "yes" | "true" | "y":
                return True
            case "no" | "false" | "n":
                return False
            case _:
                raise ValueError("Invalid answer")


class ManualQuestion(Question):
    def __init__(self, prompt: str, answer: str) -> None:
        super().__init__(prompt)
        self.answer: str = answer

    def is_correct(self, guess: str) -> bool:
        return guess.lower() == self.answer.lower()


class Quiz:
    def __init__(self, data: dict) -> None:
        self._questions: list[Question] = []
        for question in data["questions"]:
            if question["type"] == "choice":
                self._questions.append(ChoiceQuestion(
                        question["prompt"],
                        question["options"],
                        question["answer"],
                        ))
            elif question["type"] == "bool":
                self._questions.append(BoolQuestion(
                        question["prompt"],
                        question["answer"],
                        ))
            elif question["type"] == "manual":
                self._questions.append(ManualQuestion(
                        question["prompt"],
                        question["answer"],
                        ))

    def get_questions_mixed(self) -> list[Question]:
        questions_to_add = self._questions
        randomized_questions: list[Question] = []

        import random

        for _ in range(len(self._questions)):
            choice_index = random.randrange(0, len(questions_to_add))
            randomized_questions.append(questions_to_add[choice_index])
            del questions_to_add[choice_index]

        return randomized_questions


def get_letter_grade(score: float) -> str:
    if score >= 100:
        return "S"
    elif score >= 97:
        return "A+"
    elif score >= 93:
        return "A"
    elif score >= 90:
        return "A-"
    elif score >= 87:
        return "B+"
    elif score >= 83:
        return "B"
    elif score >= 80:
        return "B-"
    elif score >= 77:
        return "C+"
    elif score >= 73:
        return "C"
    elif score >= 70:
        return "C-"
    elif score >= 67: # Six seven
        return "D+"
    elif score >= 63:
        return "D"
    elif score >= 60:
        return "D-"
    elif score >= 57:
        return "F+"
    elif score >= 53:
        return "F"
    elif score >= 50:
        return "F-"
    elif score >= 40:
        return "Super F+"
    elif score > 0:
        return "Super F"
    else:
        return "Super F-"


def take_quiz(name: str) -> None:
    quiz = load_quiz(name)
    questions = quiz.get_questions_mixed()

    questions_correct: list[bool] = []

    for question in questions:
        print("\n" + question.prompt + ("(y/n)" if isinstance(question, BoolQuestion) else ""))

        if isinstance(question, ChoiceQuestion):
            question.display_answer_choices()

        guess = input("> ")

        questions_correct.append(question.is_correct(guess))

    # Score out of 100
    score = (questions_correct.count(True) / len(questions_correct)) * 100

    print("Score:", score)

    grade = get_letter_grade(score)
    print("Grade:", grade)


def load_quiz(name: str) -> Quiz:
    import json

    with open(QUIZ_FILE_PATH) as quiz_file:
        quiz_file_data = json.load(quiz_file)

    return Quiz(quiz_file_data[name])


def display_available_quizes() -> None:
    import json

    with open(QUIZ_FILE_PATH) as quiz_file:
        quiz_file_data = json.load(quiz_file)

    for quiz_name in quiz_file_data.keys():
        print(quiz_name)


if __name__ == "__main__":
    print("What quiz would you like to take?\n")
    print("Choices")
    display_available_quizes()
    choice = input("> ")
    take_quiz(choice)
