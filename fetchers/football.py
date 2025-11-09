import requests, pandas as pd, time
from io import StringIO

FOOTBALL_CSV_URLS = [
    'https://www.football-data.co.uk/mmz4281/2425/E0.csv',
    'https://www.football-data.co.uk/mmz4281/2324/E0.csv',
]

def fetch_csv(url):
    headers = {'User-Agent':'sports-bot/1.0'}
    r = requests.get(url, timeout=20, headers=headers)
    r.raise_for_status()
    return pd.read_csv(StringIO(r.text))

def normalize_football(df):
    df = df.copy()
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
    cols = [c for c in ['Date','HomeTeam','AwayTeam','FTHG','FTAG','FTR'] if c in df.columns]
    return df[cols]

def get_combined_football():
    frames = []
    for url in FOOTBALL_CSV_URLS:
        try:
            df = fetch_csv(url)
            df = normalize_football(df)
            frames.append(df)
            time.sleep(1)
        except Exception as e:
            print('fetch error', e)
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)
