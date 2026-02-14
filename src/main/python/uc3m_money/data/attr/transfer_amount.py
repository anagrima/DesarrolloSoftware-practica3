"""doc string"""
from ...account_management_exception import AccountManagementException
from .attribute import Attribute
from ...account_management_config import AMOUNT_MINIMO, AMOUNT_MAXIMO, DECIMALES_MAXIMOS
from ...account_management_config import INVALID_TRANSFER_AMOUNT


class TransferAmount(Attribute):
    """doc string"""
    # pylint: disable=too-few-public-methods
    def __init__(self, attr_value):
        super().__init__()
        self._error_message = INVALID_TRANSFER_AMOUNT
        self._attr_value = self._validate(attr_value)
    def _validate(self, attr_value):
        """doc string"""
        try:
            amount_float = float(attr_value)
        except ValueError as exc:
            raise AccountManagementException(self._error_message) from exc
        amount_str = str(amount_float)
        if '.' in amount_str:
            decimales = len(amount_str.split('.')[1])
            if decimales > DECIMALES_MAXIMOS:
                raise AccountManagementException(self._error_message)
        if amount_float < AMOUNT_MINIMO or amount_float > AMOUNT_MAXIMO:
            raise AccountManagementException(self._error_message)

        return attr_value
