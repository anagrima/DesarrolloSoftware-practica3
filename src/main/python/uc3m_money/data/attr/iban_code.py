"""Doc string"""
from .attribute import Attribute
from ...account_management_exception import AccountManagementException
from ...account_management_config import INVALID_CONTROL_DIGIT, MODULO_97, DIGITO_CONTROL
from ...account_management_config import INVALID_IBAN_FORMAT

# pylint: disable=too-few-public-methods
class IbanCode(Attribute):
    """doc string"""
    def __init__(self, attr_value):
        """doc string"""
        super().__init__()
        self._validation_pattern = r"^ES[0-9]{22}"
        self._error_message = INVALID_IBAN_FORMAT
        self._attr_value = self._validate(attr_value)

    def _validate(self, attr_value):
        """doc string"""
        attr_value = super().validate(attr_value)
        iban = attr_value
        original_code = iban[2:4]
        # replacing the control
        iban = iban[:2] + "00" + iban[4:]
        iban = iban[4:] + iban[:4]

        # Convertir el IBAN en una cadena numérica, reemplazando letras por números
        iban = (iban.replace('A', '10').replace('B', '11').
                replace('C', '12').replace('D', '13').replace('E', '14').
                replace('F', '15'))
        iban = (iban.replace('G', '16').replace('H', '17').
                replace('I', '18').replace('J', '19').replace('K', '20').
                replace('L', '21'))
        iban = (iban.replace('M', '22').replace('N', '23').
                replace('O', '24').replace('P', '25').replace('Q', '26').
                replace('R', '27'))
        iban = (iban.replace('S', '28').replace('T', '29').replace('U', '30').
                replace('V', '31').replace('W', '32').replace('X', '33'))
        iban = iban.replace('Y', '34').replace('Z', '35')

        # Mover los cuatro primeros caracteres al final

        # Convertir la cadena en un número entero
        int_i = int(iban)

        # Calcular el módulo 97
        mod = int_i % MODULO_97

        # Calcular el dígito de control (97 menos el módulo)
        dc = DIGITO_CONTROL - mod

        if int(original_code) != dc:
            # print(dc)
            raise AccountManagementException(INVALID_CONTROL_DIGIT)

        return attr_value
