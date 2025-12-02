from flask import Flask, render_template, request, redirect, url_for
import csv
import os

app = Flask(__name__)

CSV_FILE = 'communications.csv'
CSV_HEADER = ['date', 'counterpart', 'summary', 'action', 'status', 'project_name']

def read_communications():
    """Reads and parses the CSV file."""
    if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
        return []
    with open(CSV_FILE, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        return list(reader)

def write_communication(data):
    """Writes a new communication entry to the CSV file."""
    write_header = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0
    with open(CSV_FILE, 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=CSV_HEADER)
        if write_header:
            writer.writeheader()
        writer.writerow(data)

@app.route('/')
def index():
    communications = read_communications()
    return render_template('index.html', communications=communications)

@app.route('/add', methods=['POST'])
def add_communication():
    new_communication = {
        'date': request.form['date'],
        'counterpart': request.form['counterpart'],
        'summary': request.form['summary'],
        'action': request.form['action'],
        'status': request.form['status'],
        'project_name': request.form['project_name']
    }
    write_communication(new_communication)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
