from string_utils import StringUtils


class TestCapitalize:
    """Тесты для метода capitalize."""

    # Позитивные
    def test_capitalize_lowercase(self):
        assert StringUtils().capitalize("skypro") == "Skypro"

    def test_capitalize_first_letter_only(self):
        assert StringUtils().capitalize("hello world") == "Hello world"

    # Негативные/граничные
    def test_capitalize_already_capitalized(self):
        assert StringUtils().capitalize("Skypro") == "Skypro"

    def test_capitalize_numbers(self):
        assert StringUtils().capitalize("123") == "123"

    def test_capitalize_empty_string(self):
        assert StringUtils().capitalize("") == ""

    def test_capitalize_space_only(self):
        assert StringUtils().capitalize(" ") == " "


class TestTrim:
    """Тесты для метода trim."""

    # Позитивные
    def test_trim_leading_spaces(self):
        assert StringUtils().trim("   skypro") == "skypro"

    def test_trim_multiple_spaces(self):
        assert StringUtils().trim("     hello") == "hello"

    # Негативные/граничные
    def test_trim_no_spaces(self):
        assert StringUtils().trim("skypro") == "skypro"

    def test_trim_empty_string(self):
        assert StringUtils().trim("") == ""

    def test_trim_space_only(self):
        assert StringUtils().trim(" ") == ""

    def test_trim_trailing_spaces_not_removed(self):
        assert StringUtils().trim("skypro   ") == "skypro   "


class TestContains:
    """Тесты для метода contains."""

    # Позитивные
    def test_contains_symbol_present(self):
        assert StringUtils().contains("SkyPro", "S") is True

    def test_contains_substring(self):
        assert StringUtils().contains("SkyPro", "Pro") is True

    # Негативные/граничные
    def test_contains_symbol_absent(self):
        assert StringUtils().contains("SkyPro", "U") is False

    def test_contains_empty_string(self):
        assert StringUtils().contains("", "S") is False

    def test_contains_space(self):
        assert StringUtils().contains(" ", " ") is True


class TestDeleteSymbol:
    """Тесты для метода delete_symbol."""

    # Позитивные
    def test_delete_symbol_present(self):
        assert StringUtils().delete_symbol("SkyPro", "k") == "SyPro"

    def test_delete_substring(self):
        assert StringUtils().delete_symbol("SkyPro", "Pro") == "Sky"

    # Негативные/граничные
    def test_delete_symbol_absent(self):
        assert StringUtils().delete_symbol("SkyPro", "X") == "SkyPro"

    def test_delete_from_empty_string(self):
        assert StringUtils().delete_symbol("", "k") == ""

    def test_delete_space(self):
        assert StringUtils().delete_symbol("Sky Pro", " ") == "SkyPro"
