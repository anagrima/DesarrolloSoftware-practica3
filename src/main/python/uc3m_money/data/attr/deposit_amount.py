"""doc string"""
from ...account_management_exception import AccountManagementException
from .attribute import Attribute
from ...account_management_config import CERO, DEPOSIT_MAYOR_DE_CERO, INVALID_DEPOSIT_AMOUNT

class DepositAmount(Attribute):
    """doc string"""
    # pylint: disable=too-few-public-methods
    def __init__(self, attr_value):
        """doc string"""
        super().__init__()
        self._validation_pattern = r"^EUR [0-9]{4}\.[0-9]{2}"
        self._error_message = INVALID_DEPOSIT_AMOUNT
        self._error_message_limit = DEPOSIT_MAYOR_DE_CERO
        self._attr_value = self._validate(attr_value)

    def _validate(self, attr_value):
        """doc string"""
        super().validate(attr_value)
        deposit_amount = float(attr_value[4:])
        if deposit_amount == CERO:
            raise AccountManagementException(self._error_message_limit)

        return deposit_amount
