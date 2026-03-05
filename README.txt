# How to Run Your Sensor App

## 1. Prerequisites
- **Service Account Key**: Ensure `serviceAccountKey.json` is in `d:\PROJECTS\FAWS_INTERNSHIP\sensor data\`.
- **Python Dependencies**:
  ```bash
  pip install flask firebase-admin
  ```

## 2. Start the App
Run the following command in your terminal:
```bash
python app.py
```

## 3. View Dashboard
Open your web browser and go to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

## 4. Test It
Go to your Firebase Console -> Realtime Database, and manually edit the values under `sensors/`:
- Set `ph` to `9.0` -> Watch the dashboard turn red!
- Set `temperature` to `20` -> Watch it return to green.
