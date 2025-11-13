from flask import Flask, jsonify
import requests
import re

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status": "EGX30 Proxy Running OK"})

@app.route("/egx30")
def egx30():
    try:
        url = "https://markets.tradingeconomics.com/chart?s=EGX30:IND"

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

        r = requests.get(url, headers=headers, timeout=5)

        # النص الكامل للصفحة
        text = r.text

        # استخراج آخر سعر (last price)
        match = re.search(r'"last":([\d\.]+)', text)

        if match:
            price = match.group(1)
            return jsonify({
                "symbol": "EGX30",
                "price": price
            })

        return jsonify({"error": "Price not found", "raw": text[:200]})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
