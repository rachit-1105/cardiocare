from django.db import models

SEX_LABELS = {0: 'Female', 1: 'Male'}
CP_LABELS = {
    1: 'Typical angina',
    2: 'Atypical angina',
    3: 'Non-anginal pain',
    4: 'Asymptomatic',
}
FBS_LABELS = {0: 'No (<= 120 mg/dL)', 1: 'Yes (> 120 mg/dL)'}
RESTECG_LABELS = {
    0: 'Normal',
    1: 'ST-T wave abnormality',
    2: 'Left ventricular hypertrophy',
}
EXANG_LABELS = {0: 'No', 1: 'Yes'}
SLOPE_LABELS = {1: 'Upsloping', 2: 'Flat', 3: 'Downsloping'}
THAL_LABELS = {3: 'Normal', 6: 'Fixed defect', 7: 'Reversible defect'}

class Patient(models.Model):
    name = models.CharField(max_length=120)
    age = models.FloatField()
    sex = models.IntegerField()
    cp = models.IntegerField()
    trestbps = models.FloatField()
    chol = models.FloatField()
    fbs = models.IntegerField()
    restecg = models.IntegerField()
    thalach = models.FloatField()
    exang = models.IntegerField()
    oldpeak = models.FloatField()
    slope = models.IntegerField()
    ca = models.IntegerField()
    thal = models.IntegerField()
    prediction = models.IntegerField()
    remark = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Patient {self.id}: prediction {self.prediction}"

    def label_for(self, field, labels):
        return labels.get(getattr(self, field), f"Unknown ({getattr(self, field)})")

    @property
    def sex_label(self):
        return self.label_for('sex', SEX_LABELS)

    @property
    def cp_label(self):
        return self.label_for('cp', CP_LABELS)

    @property
    def fbs_label(self):
        return self.label_for('fbs', FBS_LABELS)

    @property
    def restecg_label(self):
        return self.label_for('restecg', RESTECG_LABELS)

    @property
    def exang_label(self):
        return self.label_for('exang', EXANG_LABELS)

    @property
    def slope_label(self):
        return self.label_for('slope', SLOPE_LABELS)

    @property
    def thal_label(self):
        return self.label_for('thal', THAL_LABELS)

    @property
    def ca_label(self):
        return f"{self.ca} vessel{'s' if self.ca != 1 else ''}"
