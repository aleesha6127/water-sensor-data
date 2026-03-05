
import firebase_admin
from firebase_admin import credentials, db
import os

# --- Configuration ---
SERVICE_ACCOUNT_KEY = 'serviceAccountKey.json'
DATABASE_URL = 'https://sensor-1af13-default-rtdb.firebaseio.com/' 

def initialize_admin():
    # Initialize Firebase
    if not firebase_admin._apps:
        if os.path.exists(SERVICE_ACCOUNT_KEY):
            cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
            firebase_admin.initialize_app(cred, {
                'databaseURL': DATABASE_URL
            })
            print("Firebase Initialized")
        else:
            print(f"Error: {SERVICE_ACCOUNT_KEY} not found.")
            return

    # Reference to the admin_credentials node
    ref = db.reference('admin_credentials')
    
    # Data to store
    admin_data = {
        'username': 'admin',
        'password': 'admin123'
    }

    # Set the data
    print(f"Setting admin credentials to: {admin_data}")
    ref.set(admin_data)
    print("Success! Admin credentials stored in Firebase.")

if __name__ == '__main__':
    initialize_admin()
