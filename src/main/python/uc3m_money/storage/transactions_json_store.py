"""doc string"""
from .json_store import JsonStore
from ..account_management_config import TRANSACTIONS_STORE_FILE
from ..account_management_exception import AccountManagementException
from ..account_management_config import ARCHIVO_NO_ENCONTRADO


class TransactionsJsonStore(JsonStore):
    """doc string"""
    _file_name = TRANSACTIONS_STORE_FILE
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.__initialized = False
        return cls._instance

    def __init__(self):
        """doc string"""
        if getattr(self, "__initialized", False):
            return
        super().__init__()
        if not self._file_existed:
            raise AccountManagementException(ARCHIVO_NO_ENCONTRADO)
        self.__initialized = True
