
from flask import Flask, render_template, jsonify, request, redirect, url_for, session
import firebase_admin
from firebase_admin import credentials, db
import os
from functools import wraps

app = Flask(__name__)
# Secret key needed for session management
app.secret_key = 'super_secret_sensor_key_123' 

# --- Configuration ---
# Path to your Service Account Key
SERVICE_ACCOUNT_KEY = 'serviceAccountKey.json'
# Your Firebase Realtime Database URL
DATABASE_URL = 'https://sensor-1af13-default-rtdb.firebaseio.com/' 

# --- Initialize Firebase ---
if not firebase_admin._apps:
    if os.path.exists(SERVICE_ACCOUNT_KEY):
        cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
        firebase_admin.initialize_app(cred, {
            'databaseURL': DATABASE_URL
        })
        print("Firebase Admin Initialized")
    else:
        print(f"CRITICAL ERROR: {SERVICE_ACCOUNT_KEY} not found.")
        print("Please place the file in the project directory.")

# --- Helper: Login Decorator ---
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# --- Routes ---

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Fetch credentials from Firebase
        try:
            ref = db.reference('admin_credentials')
            creds = ref.get()
            
            if creds and username == creds.get('username') and password == creds.get('password'):
                session['logged_in'] = True
                return redirect(url_for('index'))
            else:
                error = 'Invalid Credentials. Please try again.'
        except Exception as e:
            print(f"Auth Error: {e}")
            error = 'System Error during Login.'
            
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

@app.route('/')
@login_required # Protect this route
def index():
    """Renders the main dashboard."""
    return render_template('index.html')

@app.route('/api/sensors')
@login_required # Protect API as well
def get_sensor_data():
    """Fetches raw data from Firebase."""
    try:
        # Fetch from ROOT because user put data at the top level
        ref = db.reference('/') 
        data = ref.get()
        
        if not data:
            data = {'ph': 0, 'turbidity': 0, 'temperature': 0}

        if 'sensors' in data and isinstance(data['sensors'], dict):
             data = data['sensors']

        normalized_data = {k.lower(): v for k, v in data.items() if k}
            
        return jsonify(normalized_data)

    except Exception as e:
        print(f"Error fetching data: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
