"""Account manager module """
from .iban_balance import IbanBalance
from .transfer_request import TransferRequest
from .account_deposit import AccountDeposit
from .storage.transfers_json_store import TransfersJsonStore
from .storage.deposits_json_store import DepositsJsonStore
from .storage.balances_json_store import BalancesJsonStore

class AccountManager:
    """Class for providing the methods for managing the orders"""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.__initialized = False
        return cls._instance

    def __init__(self):
        if getattr(self, "__initialized", False):
            return
        self.__initialized = True

    #pylint: disable=too-many-arguments
    def transfer_request(self, from_iban: str,
                         to_iban: str,
                         concept: str,
                         transfer_type: str,
                         date: str,
                         amount: float)->str:
        """first method: receives transfer info and
        stores it into a file"""
        my_request = TransferRequest(from_iban=from_iban,
                                     to_iban=to_iban,
                                     transfer_concept=concept,
                                     transfer_type=transfer_type,
                                     transfer_date=date,
                                     transfer_amount=amount)

        transfers_store = TransfersJsonStore()
        transfers_store.add_item(my_request)
        return my_request.transfer_code

    def deposit_into_account(self, input_file:str)->str:
        """manages the deposits received for accounts"""
        deposit_obj = AccountDeposit.load_deposit_from_file(input_file)
        deposits_json_store = DepositsJsonStore()
        deposits_json_store.add_item(deposit_obj)
        return deposit_obj.deposit_signature

    def calculate_balance(self, iban:str)->bool:
        """calculate the balance for a given iban"""
        iban_balance = IbanBalance(iban)
        balances_json_store = BalancesJsonStore()
        balances_json_store.add_item(iban_balance)
        return True
