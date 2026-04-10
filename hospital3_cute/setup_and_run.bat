@echo off
chcp 65001 > nul
echo ============================================
echo  ICT12367 - Hospital3 (คลังยา) Setup
echo ============================================
echo.

echo [1] Installing Django...
pip install django

echo.
echo [2] Running migrations...
python manage.py migrate

echo.
echo [3] Creating superuser (admin / ict12367)...
python manage.py shell -c "from django.contrib.auth import get_user_model; U = get_user_model(); U.objects.filter(username='admin').exists() or U.objects.create_superuser('admin','admin@hospital.com','ict12367')"

echo.
echo [4] Adding 15 sample medicines...
python manage.py shell < add_medicines.py

echo.
echo ============================================
echo  Setup Complete!
echo ============================================
echo.
echo [5] Starting server...
echo  Open: http://127.0.0.1:8000
echo  Admin: http://127.0.0.1:8000/admin  (admin / ict12367)
echo.
python manage.py runserver
