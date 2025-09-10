"""
Lucid 0 Day 
Christian DeCoske
07/21/25
Enjoy the original version of my lab. We intend on using this
to both build offense and test defence. This was intended to mimic 
a small website's basic parts.
"""
#Imports
from flask import Flask, render_template, request, redirect
import logging
from DataBase import setup, save


# Configure logging
logging.basicConfig(filename='user_submit.log', level=logging.INFO, 
format='%(asctime)s - %(message)s')

#Flask Setup
app = Flask(__name__)

#Main Page
@app.route('/')
def index():
    return render_template('contact_us.html')

#Submiting a comment
@app.route('/submit_comment', methods=['POST'])
def submit_comment():
    comment = request.form['comment']
    setup() #Starting the database
    save(comment) #Saving the comment to database
    return render_template ('contact_us.html') 

# Add this below your other routes:
@app.route('/admin_panel')
def admin_panel():
    role = request.headers.get('X-Role')
    if role == 'admin':
        return "Welcome, Admin!"
    else:
        return "Access Denied", 403

@app.route('/secret_area')
def secret_area():
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if client_ip == '127.0.0.1':
        return "Secret Area: You must be localhost!"
    else:
        return "Forbidden: You must be localhost", 403
    
@app.route('/reset_password')
def reset_password():
    host = request.headers.get('Host')
    reset_link = f"https://{host}/do_reset?token=abc123"
    return f"Reset link: {reset_link}"

@app.route('/super_secret')
def super_secret():
    role = request.headers.get('X-Role')
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if role == 'admin' and client_ip == '127.0.0.1':
        return "Root Admin!"
    return "Nope", 403

#Starting up the website
if __name__ == '__main__':
    app.run(debug=True)
    app.run(host="127.0.0.1", port=5000)

"""
***Future Versions***
1)Add a relistic backend
2)Create Security Headers
3)Add input validations

***Pentest***
1) Can I find my flask startup bug.
2) Can I do the basic exploits sql injects, xss, pulling data from db...
3) Can I automate the exploits testing.
4) Get a better understanding of what my other scripts do.
5) Can I do this with stealth.
"""