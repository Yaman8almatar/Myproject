from flask import Flask, request, jsonify, abort

app = Flask(__name__)

def load_patients():
    patients = {}
    try:
        with open('patients.txt', 'r') as file:
            for line in file:
                line = line.strip()
                if line:  # تجاهل السطور الفارغة
                    fields = line.split(':')
                    if len(fields) == 4:  # التأكد من وجود 4 قيم
                        id, name, condition, age = fields
                        patients[name] = {"id": id, "condition": condition, "age": age}
                    else:
                        print(f"Skipping invalid line: {line} - Expected 4 values, got {len(fields)}")
    except FileNotFoundError:
        pass 
    return patients

def save_patients(patients):
    with open('patients.txt', 'w') as file:
        for name, info in patients.items():
            file.write(f"{info['id']}:{name}:{info['condition']}:{info['age']}\n")

patients = load_patients()

@app.route('/')
def hello():
    return "<h1>Welcome To The Hospital Server</h1>"

@app.route('/patients/', methods=['GET'])
def get_patients():
    return jsonify(list(patients.keys()))

@app.route('/patients/<patientCondition>', methods=['GET'])
def get_patients_by_condition(patientCondition):
    condition_patients = [patient for patient, info in patients.items() if info["condition"] == patientCondition]
    if not condition_patients:
        return jsonify(["No patients found for the given condition."])
    return jsonify(condition_patients)

@app.route('/patients/id/<patientId>', methods=['GET'])
def get_patient_by_id(patientId):
    for name, info in patients.items():
        if info["id"] == patientId:
            return jsonify({name: info})
    return jsonify({"error": "Patient not found with the given ID."}), 404

@app.route('/patients/<patientName>', methods=['POST'])
def add_patient(patientName):
    if patientName in patients:
        return jsonify({"error": "Patient already exists."}), 400
    patientCondition = request.json.get('condition')
    patientAge = request.json.get('age')
    if not patientCondition or patientAge is None:
        return jsonify({"error": "Condition and age are required."}), 400
    
    new_id = str(max((int(info['id']) for info in patients.values()), default=0) + 1)
    patients[patientName] = {"id": new_id, "condition": patientCondition, "age": patientAge}
    save_patients(patients)
    return jsonify({"message": "Patient added successfully.", "id": new_id})

@app.route('/patients/<patientName>', methods=['PUT'])
def update_patient(patientName):
    if patientName not in patients:
        return jsonify({"error": "Patient not found."}), 404
    patientCondition = request.json.get('condition')
    patientAge = request.json.get('age')
    if patientCondition is not None:
        patients[patientName]["condition"] = patientCondition
    if patientAge is not None:
        patients[patientName]["age"] = patientAge
    save_patients(patients)
    return jsonify({"message": "Patient updated successfully."})

@app.route('/patients/<patientName>', methods=['DELETE'])
def delete_patient(patientName):
    if patientName not in patients:
        return jsonify({"error": "Patient not found."}), 404
    del patients[patientName]
    save_patients(patients)
    return jsonify({"message": "Patient deleted successfully."})

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=1233)