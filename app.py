import os
from flask import Flask, request, jsonify, abort
from dotenv import load_dotenv
from model import load_model, predict_from_input, train_and_save
from fetchers.football import get_combined_football
from fetchers.tennis import get_tennis_combined
from fetchers.basketball import get_basketball_recent
from storage import init_db
from apscheduler.schedulers.background import BackgroundScheduler

load_dotenv()

ADMIN_API_KEY = os.environ.get('ADMIN_API_KEY', 'change_me')
MODEL_PATH = os.environ.get('MODEL_PATH', 'model.joblib')

app = Flask(__name__)
init_db()

model = load_model(MODEL_PATH)

scheduler = BackgroundScheduler()
def daily_job():
    try:
        df = get_combined_football()
        if not df.empty:
            train_and_save(df, MODEL_PATH)
            global model
            model = load_model(MODEL_PATH)
            print('daily job: trained')
    except Exception as e:
        print('daily job error', e)

scheduler.add_job(daily_job, 'interval', hours=24)
scheduler.start()

@app.route('/health')
def health():
    return jsonify({'status':'ok'})

@app.route('/predict', methods=['POST'])
def predict():
    global model
    if model is None:
        return jsonify({'error':'model not ready'}), 503
    data = request.get_json(silent=True) or {}
    if 'recent_goal_diff' not in data:
        return jsonify({'error':'missing recent_goal_diff'}), 400
    try:
        recent_goal_diff = float(data['recent_goal_diff'])
    except Exception:
        return jsonify({'error':'recent_goal_diff numeric required'}), 400
    p = predict_from_input(model, recent_goal_diff)
    return jsonify({'prob_home_win': p})

@app.route('/tasks/fetch-and-train', methods=['POST'])
def fetch_and_train():
    key = request.headers.get('X-API-KEY') or request.args.get('api_key')
    if key != ADMIN_API_KEY:
        abort(401)
    df = get_combined_football()
    if df.empty:
        return jsonify({'error':'no data fetched'}), 500
    clf = train_and_save(df, MODEL_PATH)
    global model
    model = load_model(MODEL_PATH)
    return jsonify({'status':'training complete', 'samples': len(df)})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
