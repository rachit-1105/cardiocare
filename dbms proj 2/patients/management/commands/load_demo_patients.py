import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from patients.models import Patient


class Command(BaseCommand):
    help = 'Load repeatable demo patient records from the bundled dataset.'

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

        created = 0
        updated = 0
        for index, row in enumerate(rows, start=1):
            patient, was_created = Patient.objects.update_or_create(
                name=f'Demo Patient {index:02d}',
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
                    'remark': 'Demo record imported from the bundled heart-disease dataset.',
                },
            )
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Loaded {len(rows)} demo patients ({created} created, {updated} updated).'
            )
        )
