# Business Heat Map Application

This is my web application that displays demographic data and business locations on an interactive map.

## Week 1 Status

My basic project setup is complete! The Flask app is running with a simple homepage.

## What I did to setup the app

### 1. Created Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run the Application

```
python app.py
```

The app runs on `http://localhost:5000`

## Project Structure

```
business-heat-map/
├── app.py                 # Main Flask app
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore rules
└── templates/
    └── index.html        # Homepage template
```

## What I accomplished this week

- [x] Set up Python virtual environment
- [x] Installed Flask and basic dependencies
- [x] Created basic file structure
- [x] Initialized Git repository
- [x] Created basic Flask app with "Hello World"
- [x] Ready for Railway deployment

## What I'm doing next (Week 2)

- Set up PostgreSQL database
- Create data models
- Add user authentication
- Start building the map interface

## How to deploy

This app should be ready to deploy on Railway. I just need to connect my GitHub repository and Railway will automatically detect it's a Python Flask app.

## Testing the app

- `/` - Homepage
- `/hello` - Simple hello world message
- `/test` - JSON API test endpoint

---

**Student:** [Tayler Hickman]  
**Course:** [CSE 499]  
**Project Week:** 1 of 14  
**Hours logged:** 7 hours
