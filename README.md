# Python Weather App

A command-line Weather Application built with Python that fetches real-time weather data using the OpenWeatherMap API and displays weather information in a clean and user-friendly format.

## Features

* Search weather by city name
* Real-time weather data
* Temperature display in Celsius
* Weather condition description
* Humidity information
* Atmospheric pressure
* Wind speed
* Visibility information
* Environment variable support using `.env`
* Error handling for invalid city names and API failures

---

## Technologies Used

* Python
* Requests
* OpenWeatherMap API
* python-dotenv
* JSON API Responses

---

## Project Structure

```text
python-weather-app/
│
├── weather.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/python-weather-app.git
cd python-weather-app
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## API Setup

### Create an OpenWeatherMap Account

Visit:

https://openweathermap.org/api

Generate a free API key.

### Create a .env File

Create a file named `.env` in the project root:

```env
api_key=YOUR_API_KEY_HERE
```

Example:

```env
api_key=1234567890abcdef1234567890abcdef
```

---

## Run the Application

```bash
python weather.py
```

---

## Example Usage

Input:

```text
Enter City: Hyderabad
```

Output:

```text
==========================
      WEATHER REPORT
==========================

City         : Hyderabad
Country      : IN
Condition    : Clear Sky
Temperature  : 32.5 °C
Feels Like   : 34.0 °C
Humidity     : 55 %
Pressure     : 1012 hPa
Wind Speed   : 4.2 m/s
Visibility   : 10000 m

==========================
```

---

## Error Handling

Invalid City:

```text
City Not Found
```

API Errors:

```text
API failed with status code : 401
```

---

## Concepts Practiced

* API Integration
* HTTP Requests
* JSON Parsing
* Environment Variables
* Exception Handling
* Python Functions
* Third-Party Libraries
* Virtual Environments

---

## Future Improvements

* Weather Emojis
* 5-Day Forecast
* Search History
* Multiple City Weather Lookup
* GUI Version using Tkinter
* Weather Dashboard using Flask

---

## Author

Vivek Kaloori
