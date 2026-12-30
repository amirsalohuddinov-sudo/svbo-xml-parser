import logging

import db

xml_logger = logging.getLogger('xml')

def insert_xml_data(file_data):
    with db.get_conn() as cursor:
        try:
            cursor.executemany('''
                INSERT INTO SVBO_XML_FILE (
                    RRN, 
                    Transaction_type, 
                    Transaction_time, 
                    Transaction_date, 
                    Transaction_currency, 
                    Account_currency, 
                    Transaction_amount, 
                    Account_amount, 
                    Fee_amount, 
                    Cashback, 
                    Surcharge, 
                    Transaction_country, 
                    Transaction_details, 
                    Settlement_date, 
                    MCC, 
                    Reversal, 
                    Acq_ins_bin, 
                    Сard_country, 
                    Card_number
                ) VALUES (
                    :1, :2, :3, :4, :5, :6, :7, :8, :9, :10, :11, :12, :13, :14, :15, :16, :17, :18, :19
                )
            ''', file_data)
        except Exception as e:
            xml_logger.error(f"{file_data[-1][-1]} | Error inserting data into SVBO_XML_FILE {e}")
