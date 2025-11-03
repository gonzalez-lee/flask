from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gates.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Gate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(20), nullable=False)  # 'rectangle' or 'ellipse'
    coordinates = db.Column(db.Text, nullable=False)  # JSON string

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'type': self.type,
            'coordinates': json.loads(self.coordinates)
        }

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    gates = Gate.query.all()
    return render_template('index.html', gates=[gate.to_dict() for gate in gates])

@app.route('/save_gate', methods=['POST'])
def save_gate():
    data = request.get_json()
    gate = Gate(
        name=data['name'],
        type=data['type'],
        coordinates=json.dumps(data['coordinates'])
    )
    db.session.add(gate)
    db.session.commit()
    return jsonify({'success': True, 'gate': gate.to_dict()})

@app.route('/update_gate/<int:gate_id>', methods=['POST'])
def update_gate(gate_id):
    data = request.get_json()
    gate = Gate.query.get_or_404(gate_id)
    gate.coordinates = json.dumps(data['coordinates'])
    db.session.commit()
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5001)