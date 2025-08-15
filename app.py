from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello Dosto, welcome to The Mahajan Devops family'

@app.route('/health')
def health():
    return 'Server is up and running'

@app.route('/sukaran')
def Sukaran():
    return 'Hello my name is sukran'

@app.route('/Mahajan')
def Mahajan():
    return 'Hello my  surname is mahajan'
