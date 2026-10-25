#!/usr/bin/env bash
# exit on error
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt

cd "dbms proj 2"
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py load_demo_patients
