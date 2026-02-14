"""doc string"""
from .attribute import Attribute
from ...account_management_config import INVALID_TRANSFER_TYPE


class TransferType(Attribute):
    """doc string"""
    # pylint: disable=too-few-public-methods
    def __init__(self, attr_value):
        """doc string"""
        super().__init__()
        self._validation_pattern = r"(ORDINARY|INMEDIATE|URGENT)"
        self._error_message = INVALID_TRANSFER_TYPE
        self._attr_value = self.validate(attr_value)
