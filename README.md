# 🌤️ City Weather App

A simple Python app that shows the current temperature and time for a city.

## 🎯 Why I built this project

I built this project to practice:

- Creating a web server with Python.
- Handling HTTP requests.
- Getting data from an external API.
- Connecting Python to a SQL Server database.

## ⚙️ How it works

1. Enter a city name on the webpage.
2. The app checks the database for the city's coordinates.
3. If the city is not saved, the app gets its coordinates from Open-Meteo and saves them.
4. The app uses the coordinates to get the current weather.
5. The webpage displays the temperature and time.

## 🧰 Technologies

- Python
- HTML, Bootstrap, and JavaScript
- SQL Server
- Open-Meteo API
- `requests` and `pyodbc`

## 📁 Main code files

- `server.py` — runs the web server and handles weather requests.
- `database.py` — connects to SQL Server and saves or reads city coordinates.
- `index.html` — contains the webpage.
- `index.js` — checks the city name and displays the weather.

## ✨ What I learned

This project helped me practice connecting a Python web server, a database, a webpage, and an external API.
