
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
import os

# Check if service account key exists
cred_path = 'serviceAccountKey.json'
if not os.path.exists(cred_path):
    print(f"Error: {cred_path} not found.")
    print("Please download your Service Account Key from Firebase Console:")
    print("Project Settings -> Service accounts -> Generate new private key")
    print("Save it as 'serviceAccountKey.json' in this directory.")
    exit(1)

# Initialize Firebase Admin
try:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
    print("Firebase Admin Initialized successfully.")

    # Initialize Firestore
    db = firestore.client()
    
    # Simple write test
    doc_ref = db.collection(u'sensor_data').document()
    doc_ref.set({
        u'message': u'Hello from Python!',
        u'timestamp': firestore.SERVER_TIMESTAMP
    })
    print(f"Document created with ID: {doc_ref.id}")
    
except Exception as e:
    print(f"Failed to initialize or write to Firebase: {e}")
