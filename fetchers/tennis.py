import requests, pandas as pd
from io import StringIO

ATP_RAW_BASE = 'https://raw.githubusercontent.com/JeffSackmann/tennis_atp/master/'
ATP_FILES = ['atp_matches_2024.csv','atp_matches_2023.csv']

def fetch_raw_csv(url):
    r = requests.get(url, timeout=20, headers={'User-Agent':'sports-bot/1.0'})
    r.raise_for_status()
    return pd.read_csv(StringIO(r.text))

def get_tennis_combined():
    frames = []
    for f in ATP_FILES:
        try:
            df = fetch_raw_csv(ATP_RAW_BASE + f)
            frames.append(df)
        except Exception as e:
            print('tennis fetch error', e)
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)
