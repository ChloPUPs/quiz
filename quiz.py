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
        return guess == self.answer

    def display_answer_choices(self) -> None:
        choices = self.options
        for choice, label in choices:
            print(f"{choice} {label}")


class BoolQuestion(Question):
    def __init__(self, prompt: str, answer: bool) -> None:
        super().__init__(prompt)
        self.answer: bool = answer

    def is_correct(self, guess: str) -> bool:
        match guess:
            case "yes" | "true":
                return True
            case "no" | "false":
                return False
            case _:
                raise ValueError("Invalid answer")


class ManualQuestion(Question):
    def __init__(self, prompt: str, answer: str) -> None:
        super().__init__(prompt)
        self.answer: str = answer

    def is_correct(self, guess: str) -> bool:
        return guess == self.answer


class Quiz:
    def __init__(self, data: dict) -> None:
        self._questions: list[Question] = data["questions"]

    def get_questions_mixed(self) -> list[Question]:
        questions_to_add = self._questions
        randomized_questions: list[Question] = []

        import random

        for _ in enumerate(questions_to_add):
            choice_index = random.randrange(0, len(questions_to_add))
            randomized_questions.append(questions_to_add[choice_index])
            del questions_to_add[choice_index]

        return randomized_questions


def take_quiz(name: str) -> None:
    quiz = load_quiz(name)
    questions = quiz.get_questions_mixed()

    for question in questions:
        print(question.prompt)

        if isinstance(question, ChoiceQuestion):
            question.display_answer_choices()

        guess = input("> ")

        if question.is_correct(guess):
            pass


def load_quiz(name: str) -> Quiz:
    import json

    with open(QUIZ_FILE_PATH) as quiz_file:
        quiz_file_data = json.load(quiz_file)

    return Quiz(quiz_file_data)


def display_available_quizes() -> None:
    pass


if __name__ == "__main__":
    print("What quiz would you like to take?")
    display_available_quizes()
    choice = input("> ")
