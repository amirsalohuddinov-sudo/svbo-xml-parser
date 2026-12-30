import logging
from contextlib import contextmanager

import oracledb
import config

logger = logging.getLogger('main.py')
logger.setLevel(logging.INFO)


class DatabaseError(Exception):
    pass


@contextmanager
def get_conn():
    if config.DB_SERVICE_NAME:
        conn = oracledb.connect(
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            host=config.DB_HOST,
            port=config.DB_PORT,
            service_name=config.DB_SERVICE_NAME,
            mode=oracledb.SYSDBA
        )
    elif config.DB_SID:
        conn = oracledb.connect(
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            host=config.DB_HOST,
            port=config.DB_PORT,
            sid=config.DB_SID
        )
    else:
        raise DatabaseError("SID, or SERVICE_NAME not defined")

    try:
        cur = conn.cursor()
        yield cur
        conn.commit()
        cur.close()
    except Exception as exp:
        logger.error(f"DB ERROR: {exp}")
        conn.rollback()
        raise DatabaseError(f"DB ERROR: {exp}") from exp
    finally:
        conn.close()
