import csv
from pathlib import Path
from datetime import timedelta

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from patients.models import Patient


DEMO_NAMES = [
    'Aarav Mehta',
    'Ananya Iyer',
    'Arjun Kapoor',
    'Diya Nair',
    'Ishaan Verma',
    'Kavya Shah',
    'Meera Reddy',
    'Neel Malhotra',
    'Nisha Patel',
    'Rohan Desai',
    'Saanvi Rao',
    'Kabir Joshi',
    'Tara Menon',
    'Vikram Singh',
    'Aditi Bansal',
    'Dev Khanna',
    'Ira Sethi',
    'Manav Arora',
    'Pooja Kulkarni',
    'Rahul Sen',
]


class Command(BaseCommand):
    help = 'Load repeatable fictional demo patient records from the bundled dataset.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=20,
            help='Number of dataset rows to import (default: 20).',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        count = options['count']
        if count < 1:
            raise CommandError('--count must be at least 1.')

        dataset_path = Path(__file__).resolve().parents[3] / 'heart_disease_dataset.csv'
        if not dataset_path.exists():
            raise CommandError(f'Dataset not found: {dataset_path}')

        with dataset_path.open(newline='', encoding='utf-8') as dataset_file:
            rows = list(csv.DictReader(dataset_file))[:count]

        if not rows:
            raise CommandError('The dataset does not contain any rows.')

        # Remove labels from the previous version of this loader, if present.
        Patient.objects.filter(name__startswith='Demo Patient ').delete()

        created = 0
        updated = 0
        for index, row in enumerate(rows, start=1):
            name = DEMO_NAMES[(index - 1) % len(DEMO_NAMES)]
            patient, was_created = Patient.objects.update_or_create(
                name=name,
                defaults={
                    'age': row['age'],
                    'sex': row['sex'],
                    'cp': row['cp'],
                    'trestbps': row['trestbps'],
                    'chol': row['chol'],
                    'fbs': row['fbs'],
                    'restecg': row['restecg'],
                    'thalach': row['thalach'],
                    'exang': row['exang'],
                    'oldpeak': row['oldpeak'],
                    'slope': row['slope'],
                    'ca': row['ca'],
                    'thal': row['thal'],
                    'prediction': row['target_binary'],
                    'remark': 'Fictional demo record imported from the bundled heart-disease dataset.',
                },
            )
            patient.created_at = timezone.now() - timedelta(days=(len(rows) - index) * 7)
            patient.save(update_fields=['created_at'])
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Loaded {len(rows)} demo patients ({created} created, {updated} updated).'
            )
        )
