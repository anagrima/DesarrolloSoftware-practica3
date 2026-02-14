"""doc string"""
from .attribute import Attribute
from ...account_management_config import INVALID_CONCEPT_FORMAT


class Concept(Attribute):
    """doc string"""
    # pylint: disable=too-few-public-methods
    def __init__(self, attr_value):
        """doc string"""
        super().__init__()
        self._validation_pattern = r"^(?=^.{10,30}$)([a-zA-Z]+(\s[a-zA-Z]+)+)$"
        self._error_message = INVALID_CONCEPT_FORMAT
        self._attr_value = self.validate(attr_value)
