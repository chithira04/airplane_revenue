# ✈️ Airplane Revenue System (Flask Mini Project)

This project is a **Flask-based web application** developed as part of a mini project assignment. It calculates the **total revenue for an airline company** based on passenger counts, flight distance, and aircraft type.

---

## 📌 Project Overview

The application allows users to input:

- Number of passengers (Economy, Business, First Class)
- Flight distance (in km)
- Aircraft type (A320, B737, A380)

It then calculates total revenue by applying:
- Base revenue per km
- Surcharges
- Discounts
- Bonuses

---

## ⚙️ Functional Requirements

### 🧾 User Input (Home Page)

- Economy passengers
- Business passengers
- First Class passengers
- Distance (km)
- Aircraft type

### 🧮 Revenue Calculation Logic

- **Base Revenue** = passengers × distance × rate

#### Additional Conditions:
- ➕ 10% surcharge if total passengers > 300  
- ➖ 5% discount if distance > 5000 km  
- 💰 ₹100,000 bonus if aircraft = A380 and passengers > 250  

### 📊 Output

- Detailed breakdown of revenue
- Final total revenue displayed on result page

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask  
- **Frontend:** HTML5, CSS (Bootstrap optional)  
- **Templating Engine:** Jinja2  

---

## 📂 Project Structure

airplane-revenue-system/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── app.py
├── requirements.txt
└── README.md

---

## ⚙️ Installation & Setup 

### Create virtual environment
python -m venv myvenv  

### Activate virtual environment

Windows:  
myvenv\Scripts\activate  

Mac/Linux:  
source venv/bin/activate  

### Install dependencies
pip install flask 

---

## ▶️ Run the Application

python app.py  

Open your browser and go to:  
http://127.0.0.1:5000/  

---

## 🧪 Sample Revenue Logic (Python)

def calculate_revenue(economy, business, first_class, distance, aircraft):
    total_passengers = economy + business + first_class

    base_revenue = total_passengers*(eco_class * eco_rate+ buss_class * buss_rate + first_class * first_rate) * distance

    # Conditions
    
    if total_passengers > 300:
        surcharge =revenue*(10/100)
    else:
        surcharge=0

    if distance > 5000:
        discount =revenue*(5/100)
     else:
        discount=0
    

    if aircraft == "A380" and total_passengers > 250:
        bonus += 100000
     else:
        bonus=0

    total_revenue = base_revenue+surcharge-discount+bonus

    return revenue

---

## 📦 Requirements

Flask==3.1.3
python==3.13.3 

---

## 🎨 Additional Features

- Responsive UI using Bootstrap (optional)
- Input validation for user entries
- Navigation bar for better UX
- Error handling for invalid inputs

---

## 📸 Screenshots

screenshot for both pages are in screenshot directory

---

## 📄 Submission Guidelines

- Include:
  - app.py  
  - templates (index.html, result.html)  
  - static (style.css)  
  - README.md 
  - requirements.txt  

- Ensure proper documentation and clean code structure.

---

## 👩‍💻 Author

- CHITHIRA CV    

---

## 📄 License

This project is for educational purposes.
