# Autism Detection App

A full-stack AI project that predicts autism tendencies based on user input.

## 📱 Frontend (Flutter)

* Simple mobile UI
* User enters text input
* Sends request to backend API

## 🌐 Backend (Django)

* REST API built with Django
* Endpoint: `/api/predict/`
* Processes input and returns prediction

## 🧠 Machine Learning

* Model: Naive Bayes (text classification)
* Uses vectorization for text input
* Predicts:

  * Autism
  * Normal

## 🔗 Project Structure

```
autism_project/
│── autism_app/        # Flutter frontend
│── speech_project/    # Django backend
```

## 🚀 How to Run

### Backend (Django)

```
cd speech_project
python manage.py runserver
```

### Frontend (Flutter)

```
cd autism_app
flutter run
```

## 📌 Features

* Mobile app + backend integration
* Real-time prediction
* Simple and scalable architecture

## 🔮 Future Improvements

* Add real dataset
* Improve ML accuracy
* Add speech-to-text
* Deploy online

## 👩‍💻 Author

Sheetal Dandge

# autism-detection-app
