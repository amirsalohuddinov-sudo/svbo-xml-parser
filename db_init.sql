CREATE TABLE SVBO_XML_FILE
(
    RRN                     VARCHAR(50),
    Transaction_type        NUMBER(20),
    Transaction_time        VARCHAR(50),
    Transaction_date        VARCHAR(50),
    Transaction_currency    NUMBER(10, 2),
    Account_currency        NUMBER(10, 2),
    Transaction_amount      NUMBER(10, 2),
    Account_amount          NUMBER(10, 2),
    Fee_amount              NUMBER(10, 2),
    Cashback                NUMBER(10, 2),
    Surcharge               NUMBER(20),
    Transaction_country     NUMBER(20),
    Transaction_details     VARCHAR(50),
    Settlement_date         VARCHAR(50),
    MCC                     VARCHAR(50),
    Reversal                VARCHAR(50),
    Acq_ins_bin             VARCHAR(50),
    Сard_country            NUMBER(20),
    Card_number             VARCHAR(50)
);
