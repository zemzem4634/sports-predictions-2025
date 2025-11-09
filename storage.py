import os
from sqlalchemy import create_engine, text

DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL:
    ENGINE = create_engine(DATABASE_URL, future=True)
else:
    ENGINE = create_engine('sqlite:///sports_production.db', future=True)

def init_db():
    try:
        with ENGINE.begin() as conn:
            conn.execute(text('''CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, value TEXT)'''))
    except Exception as e:
        print('DB init error', e)
