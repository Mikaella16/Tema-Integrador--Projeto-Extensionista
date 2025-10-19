from flask import Flask, request, jsonify, render_template
import logging
import json
import datetime

app = Flask(__name__)

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Sample data storage (in a real app, use a database)
students_data = {
    1: {'attendance': [], 'behavior': []},
    2: {'attendance': [], 'behavior': []},
    3: {'attendance': [], 'behavior': []}
}

@app.route('/welcome', methods=['GET'])
def welcome():
    logger.info(f"Request received: {request.method} {request.path}")
    return jsonify({'message': 'Welcome to the Flask API Service!'})

@app.route('/feedback', methods=['POST'])
def feedback():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    timestamp = datetime.datetime.now().isoformat()

    feedback_entry = {
        'name': name,
        'email': email,
        'message': message,
        'timestamp': timestamp
    }

    try:
        with open('feedback.json', 'r') as f:
            feedbacks = json.load(f)
    except FileNotFoundError:
        feedbacks = []

    feedbacks.append(feedback_entry)

    with open('feedback.json', 'w') as f:
        json.dump(feedbacks, f, indent=4)

    logger.info(f"Feedback received from {name} ({email})")
    return jsonify({'message': 'Feedback received successfully'})

@app.route('/api/students/<int:student_id>/attendance', methods=['POST'])
def save_attendance(student_id):
    if student_id not in students_data:
        return jsonify({'error': 'Student not found'}), 404
    
    data = request.get_json()
    attendance = data.get('attendance')
    date = data.get('date')
    
    students_data[student_id]['attendance'].append({'attendance': attendance, 'date': date})
    logger.info(f"Attendance saved for student {student_id}: {attendance} on {date}")
    return jsonify({'message': 'Attendance saved successfully'})

@app.route('/api/students/<int:student_id>/behavior', methods=['POST'])
def save_behavior(student_id):
    if student_id not in students_data:
        return jsonify({'error': 'Student not found'}), 404
    
    data = request.get_json()
    behavior = data.get('behavior')
    date = data.get('date')
    
    students_data[student_id]['behavior'].append({'behavior': behavior, 'date': date})
    logger.info(f"Behavior saved for student {student_id}: {behavior} on {date}")
    return jsonify({'message': 'Behavior saved successfully'})

@app.route('/teacher_dashboard')
def teacher_dashboard():
    return render_template('teacher_dashboard.html')

@app.route('/tutorial')
def tutorial():
    return render_template('tutorial.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
