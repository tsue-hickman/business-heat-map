from flask import Flask, render_template
import os

# Create a Flask application
app = Flask(__name__)

# Basic configurations (I'm thinking about adding security features in week 5 of my project)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-pre-production')


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/hello')
def test():
    return {
        'message': 'Flask app is working!',
        'status': 'success'
    }

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
