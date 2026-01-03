# 🎓 Student Performance Predictor

A Machine Learning–powered web application that predicts student academic performance based on key factors such as study hours, attendance, sleep duration, and socioeconomic score.  
Built using **Python**, **Streamlit**, and **scikit-learn**, the app provides an intuitive form-based interface for real-time predictions.

---

## 🚀 Features

- Dynamic input form with validation (min/max constraints)
- Real-time prediction using a trained ML model
- Clean, responsive Streamlit UI with custom CSS
- Separate prediction result page for better UX
- Beginner-friendly and easily extensible

---

## 🧠 Input Parameters

| Feature | Description | Range |
|------|------------|------|
| Study Hours | Daily study duration | 0 – 10 hours |
| Attendance (%) | Class attendance | 0 – 100 |
| Sleep Hours | Daily sleep duration | 0 – 10 hours |
| Socioeconomic Score | Normalized index | 0 – 1 |

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit, HTML/CSS
- **Backend**: Python
- **ML**: scikit-learn
- **Data Handling**: pandas, numpy

---

## 📦 Project Structure

student-performance-predictor/
│
├── app.py                     # Main Streamlit application
│
├── notebooks/
│   ├── rf_model.pkl            # Trained Random Forest model
│   └── scaler.pkl              # StandardScaler used during training
│
├── data/
│   └── student_data.csv        # Dataset used for model training
│
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation


## ▶️ How to Run Locally

### 1️⃣ Clone the repository
```bash
git clone <https://github.com/Aarchi-05/Student-Performance-Prediction>
cd student-performance-predictor
```
### 2️⃣ Create & activate virtual environment
``` bash 
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
```

### 3️⃣ Install dependencies
``` bash
pip install -r requirements.txt
```

### 4️⃣ Run the app
``` bash
streamlit run app.py
```
## 🔮 Future Enhancements

 -Convert numeric prediction into grade categories
 -Add feature importance visualization
 -Deploy on Streamlit Cloud
 -Extend dataset with more behavioral features

## 🧑‍💻 Author

Aarchi Jain
AIML Undergraduate | Machine Learning & Application Development

## 📝 License

This project is created for educational and learning purposes.

## 📚 References

scikit-learn Documentation
Streamlit Documentation
Kaggle (Student Performance Datasets)

