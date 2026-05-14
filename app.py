from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Welcome to Flask</p>"

@app.route("/about")
def about():
    return "<p>This is my first Flask app</p>"  

@app.route("/contact")  
def contact():
    return "<p>Contact page</p>"