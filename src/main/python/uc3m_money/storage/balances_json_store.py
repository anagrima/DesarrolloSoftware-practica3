"""doc string"""
from .json_store import JsonStore
from ..account_management_config import BALANCES_STORE_FILE

class BalancesJsonStore(JsonStore):
    """doc string"""
    _file_name = BALANCES_STORE_FILE
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
