from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

attendance_records = []

@app.route('/')
def index():
    return render_template('index.html', records=attendance_records)

# ADD attendance
@app.route('/add', methods=['POST'])
def add_attendance():
    data = request.get_json()

    record = {
        "id": len(attendance_records) + 1,
        "name": data['name'],
        "checkin": data['checkin'],
        "checkout": data['checkout']
    }

    attendance_records.append(record)
    return jsonify(attendance_records)

# DELETE attendance
@app.route('/delete/<int:record_id>', methods=['POST'])
def delete_attendance(record_id):
    global attendance_records
    attendance_records = [r for r in attendance_records if r["id"] != record_id]
    return jsonify(attendance_records)

# UPDATE attendance
@app.route('/update/<int:record_id>', methods=['POST'])
def update_attendance(record_id):
    data = request.get_json()

    for r in attendance_records:
        if r["id"] == record_id:
            r["name"] = data["name"]
            r["checkin"] = data["checkin"]
            r["checkout"] = data["checkout"]

    return jsonify(attendance_records)

if __name__ == '__main__':
    app.run(debug=True)
    
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Stock dashboard running ✅"

app.run(debug=True)