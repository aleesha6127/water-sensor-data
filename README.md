# 💧 Real-Time Sensor Monitoring Dashboard

A web-based dashboard that displays **live water quality sensor data** (pH, Turbidity, Temperature) fetched from **Firebase Realtime Database**, with a secure admin login and customizable alert thresholds.

---

## 🚀 Features

- 🔐 **Secure Login** — Admin authentication via credentials stored in Firebase
- 📡 **Live Sensor Data** — Auto-refreshes every 2 seconds from Firebase Realtime Database
- 📊 **Interactive Dashboard** — Sensor cards for pH, Turbidity, and Temperature
- ⚠️ **Threshold Alerts** — Adjustable sliders per sensor; critical alerts shown via modal popup
- 🎨 **Modern UI** — Built with Bootstrap 5, glassmorphism effects, and smooth animations
- 📋 **Live Data Table** — Tabular view of all sensor values and their status

---

## 🛠️ Tech Stack

| Layer      | Technology                     |
|------------|-------------------------------|
| Backend    | Python, Flask                  |
| Database   | Firebase Realtime Database     |
| Auth       | Firebase Admin SDK (Python)    |
| Frontend   | HTML5, Bootstrap 5, JavaScript |
| Firebase   | firebase-admin (Python), firebase (Node.js) |

---

## 📁 Project Structure

```
sensor data/
├── app.py                  # Flask app — routes, Firebase init, API
├── firebase_connect.py     # Firebase connection test / Firestore helper
├── init_admin.py           # One-time script to set admin credentials in Firebase
├── serviceAccountKey.json  # 🔑 Firebase Service Account Key (NOT committed to git)
├── package.json            # Node.js Firebase SDK dependency
├── templates/
│   ├── login.html          # Login page
│   └── index.html          # Main sensor dashboard
└── README.md
```

---

## ⚙️ Prerequisites

- Python 3.8+
- Node.js & npm (for Firebase JS SDK, if needed)
- A Firebase project with **Realtime Database** enabled
- A `serviceAccountKey.json` file from Firebase Console

---

## 🔧 Setup & Installation

### 1. Clone / Download the Project

```bash
cd "d:\PROJECTS\FAWS_INTERNSHIP\sensor data"
```

### 2. Install Python Dependencies

```bash
pip install flask firebase-admin
```

### 3. Install Node Dependencies (optional, for JS Firebase SDK)

```bash
npm install
```

### 4. Add Firebase Service Account Key

- Go to **Firebase Console** → Your Project → ⚙️ Project Settings → **Service Accounts**
- Click **"Generate new private key"**
- Save the downloaded file as `serviceAccountKey.json` in the project root directory

> ⚠️ **Never commit `serviceAccountKey.json` to a public repository.** Add it to `.gitignore`.

### 5. Initialize Admin Credentials (First-Time Only)

Run this script once to store the admin username and password into Firebase:

```bash
python init_admin.py
```

Default credentials set:
- **Username:** `admin`
- **Password:** `admin123`

> 💡 You can change these values directly in `init_admin.py` before running.

---

## ▶️ Running the Application

```bash
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 📡 Firebase Realtime Database Structure

Your Firebase Realtime Database should have sensor values at the root level or under a `sensors/` node:

```json
{
  "admin_credentials": {
    "username": "admin",
    "password": "admin123"
  },
  "sensors": {
    "ph": 7.2,
    "turbidity": 3.5,
    "temperature": 28.0
  }
}
```

> 💡 If data is at the root level (not under `sensors/`), the app will still read it correctly.

---

## 📊 Sensor Alert Thresholds (Defaults)

| Sensor      | Default Threshold | Unit |
|-------------|-------------------|------|
| pH          | 8.0               | pH   |
| Turbidity   | 5.0               | NTU  |
| Temperature | 35.0              | °C   |

Thresholds can be adjusted in real-time using the sliders on the dashboard.

---

## 🔌 API Endpoints

| Method | Endpoint       | Description                              |
|--------|----------------|------------------------------------------|
| GET    | `/`            | Main dashboard (requires login)          |
| GET    | `/login`       | Login page                               |
| POST   | `/login`       | Authenticate user                        |
| GET    | `/logout`      | Log out and redirect to login            |
| GET    | `/api/sensors` | Returns live sensor data as JSON         |

---

## 🧪 Testing the Dashboard

1. Start the app with `python app.py`
2. Open **Firebase Console** → Realtime Database
3. Manually edit sensor values under the database
4. Watch the dashboard cards update in real-time every 2 seconds:
   - Set `ph` to `9.0` → Card turns **red** with a CRITICAL ALERT popup
   - Set `temperature` to `20` → Card returns to **green** (OPTIMAL)

---

## 🔒 Security Notes

- Admin credentials are stored in Firebase and verified server-side
- The `/api/sensors` endpoint is protected and requires an active login session
- `serviceAccountKey.json` must be kept secret and excluded from version control

---

## 📄 License

This project was developed as part of a **FAWS Internship** project.
