import xml.etree.ElementTree as ET
import os
import logging

from db_operations import insert_xml_data

logger = logging.getLogger('settlements_pdf')
logger.setLevel(logging.INFO)

log_format = '[%(asctime)s] {%(pathname)s:%(lineno)d} : %(levelname)-8s : %(message)s'

console = logging.StreamHandler()
console.setLevel(logging.INFO)

formatter = logging.Formatter(log_format)
console.setFormatter(formatter)

file_handler = logging.FileHandler('logs/settlements_pdf.log')
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

logger.addHandler(console)
logger.addHandler(file_handler)

def proceed_xml(path, file_name, fuid):
    tree = ET.parse(path)
    root = tree.getroot()
    table = []
    for item in root.findall('./Transactions/Transaction'):
        rrn = item.find('RRN').text
        transaction_type = int(item.find('Transaction_type').text)
        transaction_time = item.find('Transaction_time').text
        transaction_date = item.find('Transaction_date').text
        transaction_currency = float(item.find('Transaction_currency').text)
        account_currency = float(item.find('Account_currency').text)
        transaction_amount = float(item.find('Transaction_amount').text)
        account_amount = float(item.find('Account_amount').text)
        fee_amount = float(item.find('Fee_amount').text) if item.find('Fee_amount') is not None and item.find(
            'Fee_amount').text else 0.0
        cashback = float(item.find('Cashback').text) if item.find('Cashback') is not None and item.find(
            'Cashback').text else 0.0
        surcharge = float(item.find('Surcharge').text) if item.find('Surcharge') is not None and item.find(
            'Surcharge').text else 0.0

        transaction_country = int(item.find('Transaction_country').text) if item.find(
            'Transaction_country') is not None and item.find('Transaction_country').text else 0
        transaction_details = item.find('Transaction_details').text if item.find(
            'Transaction_details') is not None and item.find('Transaction_details').text else ''
        settlement_date = item.find('Settlement_date').text
        mcc = item.find('MCC').text
        reversal = item.find('Reversal').text
        acq_ins_bin = item.find('Acq_ins_bin').text
        card_country = int(item.find('Сard_country').text) if item.find('Сard_country') is not None and item.find(
            'Сard_country').text else 0
        card_number = item.find('Card_number').text

        table.append([
            rrn,
            transaction_type,
            transaction_time,
            transaction_date,
            transaction_currency,
            account_currency,
            transaction_amount,
            account_amount,
            fee_amount,
            cashback,
            surcharge,
            transaction_country,
            transaction_details,
            settlement_date,
            mcc,
            reversal,
            acq_ins_bin,
            card_country,
            card_number
        ])
    insert_xml_data(table)

