from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

# Railway MySQL Connection
db = mysql.connector.connect(
    host=os.environ["MYSQLHOST"],
    user=os.environ["MYSQLUSER"],
    password=os.environ["MYSQLPASSWORD"],
    database=os.environ["MYSQLDATABASE"],
    port=os.environ["MYSQLPORT"]
)

@app.route("/", methods=["GET"])
def home():
    return "ResQnize Backend Running ✅"

@app.route("/alert", methods=["POST"])
def alert():
    data = request.json

    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO emergency_alerts (user_id, location, pulse, alert_type) VALUES (%s, %s, %s, %s)",
        (
            data["user_id"],
            data["location"],
            data["pulse"],
            data["alert_type"]
        )
    )
    db.commit()

    return jsonify({"status": "Alert Stored Successfully 🚨"})

if __name__ == "__main__":
    app.run()
