from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login.html')
def login():
    return render_template('login.html')

@app.route('/contact.html')
def contact():
    return render_template('contact.html')

@app.route('/about.html')
def about():
    return render_template('about.html')

@app.route('/menu.html')
def menu():
    return render_template('menu.html')

@app.route('/order.html')
def order():
    return render_template('order.html')

if __name__ == '__main__':
    app.run()