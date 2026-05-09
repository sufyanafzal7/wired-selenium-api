from flask import Flask, request, jsonify
from scraper import fetch_article

app = Flask(__name__)

@app.route("/get", methods=["GET"])
def get_article():
    keyword = request.args.get("keyword", "")
    if not keyword:
        return jsonify({"error": "Keyword required"}), 400

    url, summary = fetch_article(keyword)

    return jsonify({
        "registration": "FA23-BAI-061",
        "newssource": "Wired Magazine",
        "keyword": keyword,
        "url": url,
        "summary": summary
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7000)
