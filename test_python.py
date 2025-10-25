from flask import Flask, request, jsonify, abort

app = Flask(__name__)

patient_dict = {
    "John Doe": "Heart Disease",
    "Jane Smith": "Diabetes",
    "Michael Johnson": "Hypertension"
}

@app.route('/')
def hello():
    return "<h1>Welcome To The Hospital Server</h1>"

@app.route('/patients/', methods=['GET'])
def get_patients():
    return jsonify(list(patient_dict.keys()))

@app.route('/patients/<patientCondition>', methods=['GET'])
def get_patients_by_condition(patientCondition):
    condition_patients = [patient for patient, condition in patient_dict.items() if condition == patientCondition]
    if not condition_patients:
        return jsonify(["No patients found for the given condition."])
    return jsonify(condition_patients)

@app.route('/patients/<patientName>', methods=['POST'])
def add_patient(patientName):
    patientCondition = request.json.get('condition')
    if patientName in patient_dict:
        return jsonify({"error": "Patient already exists."}), 400
    patient_dict[patientName] = patientCondition
    return jsonify({"message": "Patient added successfully."})

@app.route('/patients/<patientName>', methods=['PUT'])
def update_patient(patientName):
    patientCondition = request.json.get('condition')
    if patientName not in patient_dict:
        return jsonify({"error": "Patient not found."}), 404
    patient_dict[patientName] = patientCondition
    return jsonify({"message": "Patient updated successfully."})

@app.route('/patients/<patientName>', methods=['DELETE'])
def delete_patient(patientName):
    if patientName not in patient_dict:
        return jsonify({"error": "Patient not found."}), 404
    del patient_dict[patientName]
    return jsonify({"message": "Patient deleted successfully."})

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=1233)