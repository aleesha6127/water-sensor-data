
// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";
import { getFirestore } from "firebase/firestore";

// Your web app's Firebase configuration
const firebaseConfig = {
    apiKey: "AIzaSyBYDd6UU_jH6KpcpsI2gyaj0nyPdOtOZ_E",
    authDomain: "sensor-1af13.firebaseapp.com",
    projectId: "sensor-1af13",
    storageBucket: "sensor-1af13.firebasestorage.app",
    messagingSenderId: "704788725452",
    appId: "1:704788725452:web:73a7b67e4773320291cc69",
    measurementId: "G-J0T2HB3JFB"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const analytics = typeof window !== 'undefined' ? getAnalytics(app) : null;

// Initialize Firestore
const db = getFirestore(app);

export { app, db, analytics };
