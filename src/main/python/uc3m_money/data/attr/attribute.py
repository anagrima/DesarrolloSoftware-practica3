"""Atribute definition"""
import re
from ...account_management_exception import AccountManagementException

# pylint: disable=too-few-public-methods
class Attribute:
    """Attribute class"""
    def __init__(self):
        self._validation_pattern = r""
        self._error_message = ""
        self._attr_value = ""

    def validate(self, attr_value):
        """Validate attribute name"""
        myregex = re.compile(self._validation_pattern)
        regex_matches = myregex.fullmatch(attr_value)
        if not regex_matches:
            raise AccountManagementException(self._error_message)
        return attr_value

    @property
    def value (self):
        """retrun attr_value"""
        return self._attr_value

    @value.setter
    def value (self, attr_value):
        """set attr_value"""
        self._attr_value = self.validate(attr_value)
