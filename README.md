## Live Demo
https://arandx.pythonanywhere.com/

**Caregiver account:**

username: johndoe

password: User1234


## User Roles and Permissions
### Public
- Can only browse the cat gallery and view basic cat profiles
### Volunteer
- Newly registered accounts are automatically assigned to the Volunteer group.

- Has read only access to the full cat profile, including Active Medications, Inactive Medication and Medical history
### Caregiver
Has full CRUD access across the application. Caregivers accounts are only managed manually through the Django Admin Panel. Therefore, in order to assign a Caregiver role, it is required to:
- Log in to /admin using a superuser account
- Navigate to Authentication and Authorization, then Users and select the user
- Under Permissions, in the Group section, move the user from Volunteer to Caregiver

## **As a collaborator:**


### **1. Clone the git repository**


git clone \<url-repo\>


### **2. Initialize virtual env**


python3 -m venv myvenv (venv or any other name)


### **3. Start virtual env**


source myvenv/bin/activate **or**

source myvenv/Scripts/activate


### **4. (Optional but recommended) Update the latest version of pip**


Python -m pip install --upgrade pip


### **5. Install django and other dependencies inside requirements.txt**


pip install -r requirements.txt

### **6. Apply database migrations**

python manage.py makemigrations

python manage.py migrate

### **7. Start the proyect**


python manage.py runserver
