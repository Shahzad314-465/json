import json
from flask import Flask,request,render_template
app = Flask(__name__)

@app.route('/')
def homey():
    return render_template("index.html")

@app.route('/api')
def home():
    with open('data.json', 'r') as file:
        dataa = json.load(file)
    return dataa

if __name__ == '__main__':
    app.run(debug=True)
               
               