import pytest
from string_processor import StringProcessor


class TestStringProcessorPositive:
    """Позитивные тесты: корректные входные данные."""

    def test_capitalize_first_letter(self):
        result = StringProcessor.process("привет")
        assert result == "Привет."

    def test_adds_dot_if_missing(self):
        result = StringProcessor.process("hello")
        assert result == "Hello."

    def test_keeps_existing_dot(self):
        result = StringProcessor.process("Hello.")
        assert result == "Hello."

    def test_already_capitalized_and_dotted(self):
        result = StringProcessor.process("Привет.")
        assert result == "Привет."


class TestStringProcessorNegative:
    """Негативные тесты: граничные и некорректные случаи."""

    def test_empty_string_returns_dot(self):
        result = StringProcessor.process("")
        assert result == "."

    def test_single_letter(self):
        result = StringProcessor.process("a")
        assert result == "A."


if __name__ == "__main__":
    pytest.main()
