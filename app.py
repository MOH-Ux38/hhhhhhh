from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

PRIMARY_API = "https://x7ama-info.vercel.app/xInFo?u={uid}"
SECONDARY_API = "https://foubia-info-ff.vercel.app/{uid}"

@app.route("/info", methods=["GET"])
def get_info():
    uid = request.args.get("id")
    if not uid:
        return jsonify({
            "developer": "BIMO BOT",
            "error": "missing id"
        }), 400

    apis = [PRIMARY_API, SECONDARY_API]
    data = None
    last_error = None

    for api in apis:
        try:
            url = api.format(uid=uid)
            res = requests.get(url, timeout=10)
            if res.status_code == 200:
                data = res.json()
                break  # نجح، نخرج من اللوب
            else:
                last_error = f"status code: {res.status_code}"
        except requests.exceptions.RequestException as e:
            last_error = str(e)

    if data:
        return jsonify({
            "developer": "BIMO BOT",
            "user_id": uid,
            "data": data
        })
    else:
        return jsonify({
            "developer": "BIMO BOT",
            "error": "تعذر جلب البيانات من كلا المصدرين",
            "details": last_error
        }), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)