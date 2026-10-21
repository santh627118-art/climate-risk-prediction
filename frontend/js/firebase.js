// frontend/js/firebase.js
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.8.1/firebase-app.js";
import { getAuth, createUserWithEmailAndPassword, signInWithEmailAndPassword, signOut, onAuthStateChanged } from "https://www.gstatic.com/firebasejs/10.8.1/firebase-auth.js";

const firebaseConfig = {
  apiKey: "AIzaSyDer7wZdglRDWFTpKaIHb0q4MlXBYxX_WU",
  authDomain: "climate-risk-83177.firebaseapp.com",
  projectId: "climate-risk-83177",
  storageBucket: "climate-risk-83177.firebasestorage.app",
  messagingSenderId: "556244450494",
  appId: "1:556244450494:web:40f4b9d6e571a3f9df32ef",
  measurementId: "G-RC02WZ7BK2"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);

export { createUserWithEmailAndPassword, signInWithEmailAndPassword, signOut, onAuthStateChanged };