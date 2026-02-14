"""doc string"""
from .json_store import JsonStore
from ..account_management_config import TRANSFERS_STORE_FILE
from ..account_management_exception import AccountManagementException
from ..account_management_config import ELEMENTO_DUPLICADO


class TransfersJsonStore(JsonStore):
    """doc string"""
    _file_name = TRANSFERS_STORE_FILE
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            # si no existe la instancia, la creamos
            cls._instance = super().__new__(cls)
            cls._instance.__initialized = False  # todavía no está lista
        return cls._instance

    def __init__(self):
        """doc string"""
        if self.__initialized:
            return  # si ya estaba lista, no hacemos nada
        super().__init__()
        self.__initialized = True  # ahora ya está lista

    def add_item(self, new_transfer):
        """doc string"""
        self.load_list_from_file()
        for old_transfer in self.data_list:
            if old_transfer == new_transfer.to_json():
                raise AccountManagementException(ELEMENTO_DUPLICADO)
        super().add_item(new_transfer)
