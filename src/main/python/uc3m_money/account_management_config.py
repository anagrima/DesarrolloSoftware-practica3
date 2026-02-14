"""Global constants for finding the path"""
import os.path
JSON_FILES_PATH = os.path.join(os.path.dirname(__file__),"../../../unittest/JSONFiles/")
JSON_FILES_DEPOSITS = JSON_FILES_PATH + "/deposits/"
TRANSFERS_STORE_FILE = JSON_FILES_PATH + "transfers_store.json"
DEPOSITS_STORE_FILE = JSON_FILES_PATH + "deposits_store.json"
TRANSACTIONS_STORE_FILE = JSON_FILES_PATH + "transactions.json"
BALANCES_STORE_FILE = JSON_FILES_PATH + "balances.json"

#MENSAJES DE ERROR
ELEMENTO_DUPLICADO = "Duplicated transfer in transfer list"
ARCHIVO_NO_ENCONTRADO = "Wrong file  or file path"
ERROR_JSON = "JSON Decode Error - Wrong JSON Format"
INPUT_FILE_NO_ENCONTRADO = "Error: file input not found"
CLAVE_INVALIDA = "Error - Invalid Key in JSON"
IBAN_NO_ENCONTRADO = "IBAN not found"
INVALID_TRANSFER_AMOUNT = "Invalid transfer amount"
INVALID_DATE_FORMAT = "Invalid date format"
INVALID_CONCEPT_FORMAT = "Invalid concept format"
INVALID_DEPOSIT_AMOUNT = "Error - Invalid deposit amount"
INVALID_IBAN_FORMAT = "Invalid IBAN format"
INVALID_TRANSFER_TYPE = "Invalid transfer type"
DEPOSIT_MAYOR_DE_CERO = "Error - Deposit must be greater than 0"
INVALID_CONTROL_DIGIT = "Invalid IBAN control digit"
DIA_INVALIDO = "Transfer date must be today or later."

#NUMEROS MÁGICOS
CERO = 0
DATE_MINIMO = 2025
DATE_MAXIMO = 2050
AMOUNT_MINIMO = 10
AMOUNT_MAXIMO = 10000
DECIMALES_MAXIMOS = 2
MODULO_97 = 97
DIGITO_CONTROL = 98
