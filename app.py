# Simone Lojeck
# 11/15/2025
# CIS256 33284, Fall 2025
# Programming Assignment 5 (PA5)- Flask Login Form

from flask import Flask, request, render_template_string
from flask_bcrypt import Bcrypt

app = Flask(__name__)
bcrypt = Bcrypt(app)  # Hash passwords

def is_username_valid(username):
    """ Function to check if the username is valid
            -->  Must not contain special characters (except: Underscore allowed) """
    for character in username:
        if not character.isalnum() and character != '_': # check for non-alphanumeric character
            return False
    return True

def is_password_valid(password):
    """ Function to check if the password is valid
            -->  Must be at least 8 characters long
            -->  Must contain at least one letter and one number"""

    # Check for min length
    if len(password) < 8:
        return False

    # Check to ensure contains a letter
    cnt_alpha = 0
    for character in password:
        if character.isalpha(): # if letter is included
            cnt_alpha += 1
    if cnt_alpha == 0:
        return False

    # Check to ensure contains a number
    cnt_digit = 0
    for character in password:
        if character.isdigit(): # if numeric character included
            cnt_digit += 1
    if cnt_digit == 0:
        return False

    # if all checks passed
    return True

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

    # Check validity of username and password
    valid_username = is_username_valid(username)
    valid_password = is_password_valid(password)

    # If valid username & password post to page
    if valid_username and valid_password:
        # hash password
        hassed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        # Return login
        return f'Username: {username}, Password (encrypted): {hassed_password}'

    # Else indicate username or password invalid
    else:
        if not valid_username and valid_password:
            return f'Invalid username = {username}'
        elif not valid_password and valid_username:
            return f'Invalid password = {password}'
        elif not valid_username and not valid_password:
            return f'Invalid username = {username} and password = {password}'


if __name__ == "__main__":
    #app.run(debug=True)
    app.run(debug=True, host='localhost', port=5100)

