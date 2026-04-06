from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

SUBSCRIBERS_FILE = 'subscribers.txt'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form.get('email')
    if email:
        with open(SUBSCRIBERS_FILE, 'a') as f:
            f.write(email + '\n')
        print(f"New subscriber: {email}")
        # In a real application, you might redirect to a thank you page
        return redirect(url_for('success'))
    return redirect(url_for('index')) # Redirect back if no email

@app.route('/success')
def success():
    return "<h1>Thank you for subscribing!</h1><p>You'll receive your first newsletter soon.</p>"

if __name__ == '__main__':
    # Ensure the templates folder exists for Flask to find index.html
    if not os.path.exists('templates'):
        os.makedirs('templates')
    # Move index.html into the templates folder
    if os.path.exists('index.html') and not os.path.exists('templates/index.html'):
        os.rename('index.html', 'templates/index.html')
    elif os.path.exists('../index.html') and not os.path.exists('templates/index.html'):
        os.rename('../index.html', 'templates/index.html')

    app.run(debug=True, host='0.0.0.0', port=5000)
