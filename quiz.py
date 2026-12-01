from abc import abstractmethod, ABC

QUIZ_FILE_PATH = "./quiz_data.json"


class Question(ABC):
    def __init__(self, prompt: str) -> None:
        self.prompt: str = prompt

    @abstractmethod
    def is_correct(self, guess: str) -> bool:
        return False


class ChoiceQuestion(Question):
    def __init__(self, prompt: str, options: dict[str, str], answer: str) -> None:
        super().__init__(prompt)
        self.options: dict[str, str] = options
        self.answer: str = answer

    def is_correct(self, guess: str) -> bool:
        return guess == self.answer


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
        self.questions: list[Question] = data["questions"]


def take_quiz(name: str) -> None:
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
