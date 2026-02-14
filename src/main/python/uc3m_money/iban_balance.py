"""doc string"""
from datetime import datetime, timezone
from .data.attr.iban_code import IbanCode
from .account_management_exception import AccountManagementException
from .storage.transactions_json_store import TransactionsJsonStore
from .account_management_config import IBAN_NO_ENCONTRADO
from .account_management_config import CERO


class IbanBalance:
    """doc string"""
    def __init__(self, iban):
        """doc string"""
        self._iban = IbanCode(iban).value
        self.__last_balance_time = datetime.timestamp(datetime.now(timezone.utc))
        self.__balance = self.calculate_iban_balance()

    def calculate_iban_balance(self):
        """doc string"""
        transactions_store = TransactionsJsonStore()
        transactions_list = transactions_store.data_list
        iban_found = False
        current_balance = CERO
        for transaction in transactions_list:
            if transaction["IBAN"] == self._iban:
                current_balance += float(transaction["amount"])
                iban_found = True
        if not iban_found:
            raise AccountManagementException(IBAN_NO_ENCONTRADO)
        return current_balance

    def to_json(self):
        """doc string"""
        return {"IBAN": self._iban,
                "time": self.__last_balance_time,
                "BALANCE": self.__balance}
