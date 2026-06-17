from flask import Flask, request, jsonify, redirect, render_template, url_for, abort
from flask_sqlalchemy import SQLAlchemy
import string
import random
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'shortener.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(16), unique=True, nullable=False)
    original_url = db.Column(db.Text, nullable=False)


def generate_code(length=6):
    alphabet = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choice(alphabet) for _ in range(length))
        if not URLMap.query.filter_by(code=code).first():
            return code


def create_tables():
    with app.app_context():
        db.create_all()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/shorten', methods=['POST'])
def shorten():
    data = request.get_json(silent=True) or request.form
    original_url = data.get('url')
    if not original_url:
        return jsonify({'error': 'Missing "url" parameter.'}), 400

    code = generate_code()
    mapping = URLMap(code=code, original_url=original_url)
    db.session.add(mapping)
    db.session.commit()

    short_url = url_for('redirect_to_original', code=code, _external=True)
    return jsonify({'code': code, 'short_url': short_url, 'original_url': original_url})


@app.route('/<code>')
def redirect_to_original(code):
    mapping = URLMap.query.filter_by(code=code).first()
    if mapping:
        return redirect(mapping.original_url)
    abort(404)


if __name__ == '__main__':
    create_tables()
    app.run(host='0.0.0.0', port=5000, debug=True)
