# Test the hello world flask app

from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

if __name__ == '__main__':
    #app.run(debug=True)
    app.run(debug=True, host='localhost', port=5055)