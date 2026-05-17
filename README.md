# 🏎 RACEVAULT — Race Cars Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![CSV](https://img.shields.io/badge/Storage-CSV-green?style=for-the-badge)

**A full-stack web application for managing race cars — built with Python, Flask, and a sleek dark dashboard UI.**

[Features](#-features) • [Tech Stack](#-tech-stack) • [Project Structure](#-project-structure) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-endpoints)

</div>

---

## 🖥 Preview

> Dark-themed racing dashboard with real-time statistics, speed podium, analytics charts, and full CRUD operations.

```
═══════════════════════════════════════════
  🏎  RACEVAULT SERVER STARTING...
  🌐  Open: http://127.0.0.1:5000
═══════════════════════════════════════════
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 🚗 **Add Cars** | Add Basic Cars, Race Cars, or Formula Cars with full validation |
| ✏️ **Edit Cars** | Update any car's data directly from the dashboard |
| 🗑️ **Delete Cars** | Remove individual cars or clear the entire garage |
| 📊 **Live Statistics** | Total cars, top speed, average mileage — updated in real time |
| 🏆 **Speed Podium** | Top 5 fastest race cars ranked automatically |
| 📈 **Analytics** | 4 interactive charts — speed, mileage, type distribution, year |
| 🔍 **Search & Filter** | Filter by type (Basic / Race / Formula) and search by name or team |
| 📤 **Export CSV** | Download your entire garage as a `.csv` file |
| 💾 **Persistent Storage** | All data saved to `records/cars.csv` via Python backend |
| 🌐 **REST API** | Full Flask API with GET, POST, PUT, DELETE endpoints |

---

## 🛠 Tech Stack

### Backend
- **Python 3.10+** — core language
- **Flask** — lightweight web framework & REST API
- **CSV** — persistent data storage (no database required)
- **OOP** — class hierarchy with inheritance, encapsulation, properties

### Frontend
- **HTML5 / CSS3 / Vanilla JavaScript** — no frontend framework needed
- **Chart.js** — interactive analytics charts
- **Font Awesome** — icons
- **Google Fonts** — Exo 2, Rajdhani, Share Tech Mono

### Architecture
- **MVC-inspired** — Models, Data Manager, UI separated into layers
- **REST API** — Flask serves both the HTML and JSON endpoints
- **Custom Iterator** — `CarIterator` class for iterating over cars
- **Generator** — `year_record_generator` for efficient record access
- **Decorator** — `@log_action` logs every file operation with timestamp

---

## 📁 Project Structure

```
ITP_Final_Project/
│
├── app.py                        ← Flask server & REST API
│
├── src/
│   ├── main.py                   ← Console entry point (alternative)
│   │
│   ├── models/
│   │   ├── car.py                ← Base Car class
│   │   ├── race_car.py           ← RaceCar (inherits Car)
│   │   └── formula_car.py        ← FormulaCar (inherits RaceCar)
│   │
│   ├── data_manager/
│   │   ├── file_manager.py       ← CSV read/write with @log_action
│   │   └── record_manager.py     ← Business logic, iterator, generator
│   │
│   └── ui/
│       └── menu.py               ← Console menu (alternative UI)
│
├── static/
│   └── index.html                ← Full web dashboard (1100+ lines)
│
├── tests/
│   └── test_race_cars.py         ← Unit tests (unittest)
│
├── records/
│   └── cars.csv                  ← Auto-generated data storage
│
└── requirements.txt
```

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/muchanroma2501/ITP_Final_Project.git
cd ITP_Final_Project
```

### 2. Create a virtual environment
```bash
python -m venv .venv
```

Activate it:
- **Windows:** `.venv\Scripts\activate`
- **Mac/Linux:** `source .venv/bin/activate`

### 3. Install dependencies
```bash
pip install flask
```

### 4. Run the server
```bash
python app.py
```

### 5. Open in browser
```
http://127.0.0.1:5000
```

---

## 🚀 Usage

### Web Dashboard (recommended)
Run `python app.py` and open `http://127.0.0.1:5000` in your browser.

### Console Mode (alternative)
```bash
cd src
python main.py
```

### Run Tests
```bash
python -m pytest tests/
```
or
```bash
python -m unittest tests/test_race_cars.py -v
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/cars` | Get all cars |
| `POST` | `/api/cars` | Add a new car |
| `PUT` | `/api/cars/<id>` | Update a car by ID |
| `DELETE` | `/api/cars/<id>` | Delete a car by ID |
| `GET` | `/api/stats` | Get statistics summary |

### Example — Add a Car
```json
POST /api/cars
Content-Type: application/json

{
  "type": "FormulaCar",
  "brand": "Ferrari",
  "model": "SF-23",
  "year": 2023,
  "mileage": 5000,
  "top_speed": 372,
  "engine_cc": 1600,
  "team": "Scuderia Ferrari",
  "formula_class": "F1",
  "downforce_kg": 820,
  "championships": 16
}
```

---

## 🏗 OOP Design

```
Car
 ├── brand, model, year, mileage
 ├── Validation: regex, year range, mileage ≥ 0
 ├── to_dict(), display_info()
 │
 └── RaceCar (extends Car)
      ├── top_speed, engine_cc, team
      ├── records: list of race results
      ├── add_record(year, event, speed, position)
      │
      └── FormulaCar (extends RaceCar)
           ├── formula_class: F1/F2/F3/FE/IndyCar/NASCAR
           ├── downforce_kg, championships
           └── Validation: formula_class must be in allowed set
```

---

## 🧪 Tests

Unit tests cover all core classes and logic:

```
TestCar           — creation, validation, mileage setter
TestRaceCar       — inheritance, add_record, top_speed update
TestFormulaCar    — formula_class validation, championships setter
TestRecordManager — CRUD, filtering, statistics, iterator, generator
```

Run with:
```bash
python -m unittest tests/test_race_cars.py -v
```

---

## 👤 Author

**Nurdaulet, Ramazan, Mukhammajan** — ITP Final Project  
🔗 [github.com/muchanroma2501](https://github.com/muchanroma2501)

---

<div align="center">
Made with ❤️ and Python 🐍
</div>
