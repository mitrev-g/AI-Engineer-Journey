from abc import ABC, abstractmethod
from string import punctuation

class TextStep(ABC):
    @abstractmethod
    def apply(self, text: str) -> str:
        """
        Transform the text and return the result.
        """
    def __repr__(self) -> str:
        return f"{type(self).__name__}()"
class Lowercase(TextStep):

    # Time Complexity: O(n) where n is the length of the string. 
    # Space Complexity: O(n) lower() returns a new string, doesn't modify the existing one.
    def apply(self, text: str) -> str:
        return text.lower()
    
class StripPunctuation(TextStep):

    # Time Complexity: O(n) - where n is the length of the string. characters in punctuation are a fixed amount(32) - k. Because we go through each character it is O(n * k) for checking if the character is one of the 32 punctuation signs. -> k i s constant so answer is O(n)
    # Space Complexity: O(n) - it creates a new string out of an iterable
    def apply(self, text: str) -> str:
        return "".join(ch for ch in text if ch not in punctuation)
class CollapseWhitespace(TextStep):

    # Time Complexity: O(n) - where n is the length of the string and goes to n if there are no white spaces in the string
    # Space Complexity: O(n) - .split is O(n) and .join is another O(n), but they happen sequentially and not at the same time
    def apply(self, text: str) -> str:
        return " ".join(text.split())
class Truncate(TextStep):
    def __init__(self, max_chars: int) -> None:
        if type(max_chars) != int:
            raise TypeError("Max chars must be an int")
        if max_chars <= 0:
            raise ValueError("Max chars must be more than 0")
        self.max_chars = max_chars

    # Time Complexity:O(k) where k = min(max_chars, len(text)) - limited by max_chars and by the length of the resulting slice.
    # Space Complexity: O(k) where k = min(max_chars, len(text)) - because the slice size is limited by one of these
    def apply(self, text: str) -> str:
        return text[:self.max_chars]
    def __repr__(self) -> str:
        return f"{type(self).__name__}(max_chars={self.max_chars})"

class Pipeline():
    # Time Complexity: O(n) where n is amount of steps in pipeline
    # Space Complexity: O(n) where n is amount of steps in pipeline to hold in self.steps
    def __init__(self, steps: list[TextStep]) -> None:
        for step in steps:
            if not isinstance(step, TextStep):
                raise TypeError(f'{step} is not a valid step')
        self._steps = steps.copy()

    # Time Complexity: O(n * m) where m is the amount of steps and n is the length of the string.
    # Space Complexity: O(n): where n is the length of the res string.
    def run(self, text: str) -> str:
        res = text
        for step in self._steps:
            res = step.apply(res)
        return res


    def __len__(self) -> int:
        return len(self._steps)