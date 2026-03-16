1. Clone repo
2. pip install -r requirements.txt
3. create postgres db billing_db
4. python manage.py migrate
5. python manage.py createsuperuser
6. python manage.py runserver
7. redis-server
8. celery -A myproject worker -l info