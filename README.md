# 🌧️ Agriculture Rainwater Management System

A web-based application that helps farmers monitor rainfall, manage water storage, and optimize irrigation practices using real-time rainfall records and crop information.

## 🚀 Features

* 🌦️ Add and store rainfall data
* 🏞️ Village-wise rainfall monitoring
* 💧 Water tank capacity and current storage tracking
* 🌱 Crop-based water management
* 📊 Rainfall reports and analysis
* 🖼️ User-friendly interface with agricultural visuals
* 🗄️ MySQL database integration

---

## 🛠️ Tech Stack

**Frontend**

* HTML5
* CSS3
* JavaScript

**Backend**

* Python
* Flask

**Database**

* MySQL

**Libraries**

* Pandas
* NumPy
* Matplotlib
* mysql-connector-python

---

## 📂 Project Structure

```text
Agriculture-Rainwater-Management-System/
│
├── app.py
├── requirements.txt
├── database.sql
├── rainfall.csv
│
├── templates/
│   ├── index.html
│   ├── add_data.html
│   └── report.html
│
└── static/
    ├── style.css
    ├── script.js
    └── images/
        ├── logo.png
        ├── rainfall-chart.png
        ├── water-tank.jpg
        ├── irrigation-system.jpg
        └── dashboard-banner.jpg
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/rakeshgangaraju10/Agriculture-Rainwater-Management-System.git
cd Agriculture-Rainwater-Management-System
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the database

Open MySQL and execute:

```sql
SOURCE database.sql;
```

### 4. Configure database credentials

Update the following section in `app.py`:

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="rainwater_db"
)
```

### 5. Run the application

```bash
python app.py
```

### 6. Open in browser

```text
http://127.0.0.1:5000
```

---

## 📋 Database Schema

```sql
CREATE TABLE rainfall_data (
    id INT PRIMARY KEY AUTO_INCREMENT,
    date_record DATE,
    village VARCHAR(100),
    rainfall_mm FLOAT,
    tank_capacity FLOAT,
    current_storage FLOAT,
    crop_name VARCHAR(50)
);
```

---

## 📈 Future Enhancements

* Weather API integration
* IoT-based rainfall sensors
* Automatic irrigation recommendations
* SMS and email alerts for farmers
* Mobile application support
* Machine Learning-based rainfall prediction
* Interactive dashboards and analytics

---

## 🎯 Learning Outcomes

* Flask web application development
* MySQL database operations
* Data analysis using Pandas
* Frontend integration with Python backend
* Agricultural water resource management concepts

---

## 👨‍💻 Author

**Rakesh Gangaraju**

* GitHub: https://github.com/rakeshgangaraju10
* Email: [rakeshgangaraju@gmail.com](mailto:rakeshgangaraju@gmail.com)

---

## 📜 License

This project is intended for educational and academic purposes.
