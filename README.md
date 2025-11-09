SPORTS PREDICTIONS - SIMPLE REAL DATA PACKAGE (Tokenless)

Bu paket: **kolay ve doğrudan çalıştırılabilir** bir proje içerir.
- Gerçek veriler: Football-Data CSV'leri (public), JeffSackmann tennis CSV (GitHub raw), balldontlie (basketball public API)
- Flask API: /health, /predict, /tasks/fetch-and-train
- Model: scikit-learn LogisticRegression (baseline)
- Deploy: Dockerfile + .render.yaml (Render.com ile çalışır)

Önemli: Web sitelerinin kullanım şartlarına uy. Football-Data ve JeffSackmann açık veri sağlar. Diğer siteler için robots.txt kontrol et.

Basit kurulum (mala anlatır gibi):
1) ZIP'i indir ve aç (ör: masaüstüne çıkart). Klasör adı: sports_predictions_real_simple
2) GitHub'da yeni bir repo oluştur (ör: sports-predictions-2025)
3) İçindeki tüm dosyaları GitHub'a yükle (Upload files veya git push)
4) Render.com'a gir, New -> Web Service -> repo'yu seç -> Deploy (Docker ile çalışacak)
5) Deploy bitince: https://<your-service>.onrender.com/health adresine git, {'status':'ok'} görmelisin.
6) Model eğit: curl -X POST https://<your-service>/tasks/fetch-and-train -H "X-API-KEY: <ADMIN_API_KEY>"
7) Tahmin al: curl -X POST https://<your-service>/predict -H 'Content-Type: application/json' -d '{"recent_goal_diff":1.0}'

Hepsi bu kadar. Sorun olursa söyle, adım adım yol gösteririm.
