"""doc string"""
import unittest

from uc3m_money.storage.deposits_json_store import DepositsJsonStore
from uc3m_money.storage.transfers_json_store import TransfersJsonStore


class TestSingleton(unittest.TestCase):
    """Test class for singleton pattern"""
    def test_deposit(self):
        """Test for deposits singleton"""
        my_deposit_store1 = DepositsJsonStore()
        my_deposit_store2 = DepositsJsonStore()
        self.assertEqual(my_deposit_store1, my_deposit_store2)

    def test_transfer(self):
        """Test for transfers singleton"""
        my_transfer_store1 = TransfersJsonStore()
        my_transfer_store2 = TransfersJsonStore()
        self.assertEqual(my_transfer_store1, my_transfer_store2)

if __name__ == '__main__':
    unittest.main()
