# Simone Lojeck
# 11/15/2025
# CIS256 33284, Fall 2025
# Programming Assignment 5 (PA5)- Flask Login Form

from flask import Flask, request, render_template_string

app = Flask(__name__)

# Route -> Login Form display
@app.route('/login', methods=['GET'])
def login_form():
    form_html ='''
    <form method="POST" action="/login">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username">
        <label for="password">Password:</label>
        <input type="password" id="password" name="password">
        <input type="submit" value="Login">
    </form>
    '''
    return render_template_string(form_html)

# Route -> Form Submission
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    # Return login
    return f'Username: {username}, Password: {password}'

if __name__ == "__main__":
    #app.run(debug=True)
    app.run(debug=True, host='localhost', port=5100)

