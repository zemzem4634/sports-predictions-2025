import requests, pandas as pd
# using balldontlie API (no token required) for recent NBA games
BASE = 'https://www.balldontlie.io/api/v1/games'

def get_basketball_recent(per_page=25):
    params = {'per_page': per_page}
    r = requests.get(BASE, params=params, timeout=10, headers={'User-Agent':'sports-bot/1.0'})
    r.raise_for_status()
    data = r.json().get('data', [])
    if not data:
        return pd.DataFrame()
    # create simple df with home_score/visitor_score placeholders
    rows = []
    for g in data:
        rows.append({
            'date': g.get('date'),
            'home_team': g.get('home_team', {}).get('full_name'),
            'visitor_team': g.get('visitor_team', {}).get('full_name'),
            'home_score': g.get('home_team_score'),
            'visitor_score': g.get('visitor_team_score')
        })
    return pd.DataFrame(rows)
