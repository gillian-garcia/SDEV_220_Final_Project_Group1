**As a collaborator:**


**1. Clone the git repository**


git clone \<url-repo\>


**2. Initialize virtual env**


python3 -m venv myvenv (venv or any other name)


**3. Start virtual env**


source myvenv/bin/activate **or**

source myvenv/Scripts/activate


**4. (Optional but recommended) Update the latest version of pip**


Python -m pip install --upgrade pip


**5. Install django and other dependencies inside requirements.txt**


pip install -r requirements.txt

**6. Apply database migrations**

python manage.py makemigrations

python manage.py migrate

**7. Start the proyect**


python manage.py runserver
