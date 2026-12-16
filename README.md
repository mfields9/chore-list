# Task Tracker/ Chore list
Live site: https://chore-list.onrender.com/ 

## What it does
For people who like to have to-do lists and organize their daily chores. This allows you to add unique chores to a list and have the ability to cross them off as you finish them. 

## How I used AI
I am a beginner learning Python and Flask. Build a small Flask app:
that makes a to do list that you can add daily chores to.

Requirements:
- app.py with app = Flask(__name__) and one route per page
- templates/base.html with a main navigation bar linking every page
  and a footer; every other page extends it with {% block content %}
- at least 3 HTML pages: index.html plus at least two more
- at least one HTML form that the app processes and responds to
- Bootstrap 5 from a CDN for styling, no other frameworks
- no database: keep data in a Python list or read it from a JSON file
- requirements.txt containing Flask and gunicorn
- end app.py with: if __name__ == "__main__": app.run(debug=True)

Show every file with its full path, and explain each file in one
or two sentences.

## How to run it
pip install -r requirements.txt
python app.py
