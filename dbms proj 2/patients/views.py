from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm
import numpy as np
import pandas as pd
import os
import joblib
from tensorflow.keras.models import load_model

# Load the model and training-time preprocessors once
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'heart_disease_model.keras')
SCALER_PATH = os.path.join(BASE_DIR, 'scaler.joblib')
IMPUTER_PATH = os.path.join(BASE_DIR, 'imputer.joblib')
model = load_model(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
imputer = joblib.load(IMPUTER_PATH)

FEATURES = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs',
            'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']

def keras_predict(data_dict):
    data = pd.DataFrame([[float(data_dict[f]) for f in FEATURES]], columns=FEATURES)
    x_imputed = pd.DataFrame(imputer.transform(data), columns=FEATURES)
    x_scaled = scaler.transform(x_imputed)
    pred = model.predict(x_scaled, verbose=0)
    score = float(np.ravel(pred)[0])
    return 1 if score > 0.4 else 0


def home(request):
    return render(request, 'patients/home.html')


def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            inst = form.save(commit=False)
            patient_data = form.cleaned_data
            pred = keras_predict(patient_data)
            inst.prediction = pred
            inst.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'patients/add_patient.html', {'form': form})


def patient_list(request):
    patients = Patient.objects.order_by('-created_at')
    count = patients.count()
    return render(request, 'patients/patient_list.html', {'patients': patients, 'count': count})


def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/patient_detail.html', {'patient': patient})


def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')
    return render(request, 'patients/delete_patient_confirm.html', {'patient': patient})


def delete_all_patients(request):
    if request.method == 'POST':
        Patient.objects.all().delete()
        return redirect('patient_list')
    return render(request, 'patients/delete_all_confirm.html')
