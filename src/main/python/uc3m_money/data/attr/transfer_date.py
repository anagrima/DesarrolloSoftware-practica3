"""doc string"""
from datetime import datetime, timezone
from ...account_management_exception import AccountManagementException
from .attribute import Attribute
from ...account_management_config import INVALID_DATE_FORMAT, DIA_INVALIDO, DATE_MINIMO, DATE_MAXIMO


class TransferDate(Attribute):
    """doc string"""
    # pylint: disable=too-few-public-methods
    def __init__(self, attr_value):
        """doc string"""
        super().__init__()
        self._validation_pattern = r"^(([0-2]\d|3[0-1])\/(0\d|1[0-2])\/\d\d\d\d)$"
        self._error_message = INVALID_DATE_FORMAT
        self._attr_value = self._validate(attr_value)
    def _validate(self, attr_value):
        """doc string"""
        attr_value = super().validate(attr_value)

        try:
            my_date = datetime.strptime(attr_value, "%d/%m/%Y").date()
        except ValueError as ex:
            raise AccountManagementException(self._error_message) from ex

        if my_date < datetime.now(timezone.utc).date():
            raise AccountManagementException(DIA_INVALIDO)

        if my_date.year < DATE_MINIMO or my_date.year > DATE_MAXIMO:
            raise AccountManagementException(self._error_message)
        return attr_value
