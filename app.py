
from flask import Flask, request, redirect, jsonify, render_template
from db import save_url, get_original_url, get_short_code, short_code_exists
from url_shortener import generate_short_code
from urllib.parse import urlparse

app = Flask(__name__)

def is_valid_url(url):
    parsed = urlparse(url)

    return (
        parsed.scheme in ['http', 'https']
        and bool(parsed.netloc)
        and '.' in parsed.netloc
    )


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/shorten', methods=['POST'])
def shorten():
    original_url = request.form['original_url']

    if not is_valid_url(original_url):
        return "Invalid URL! Please enter a valid website URL."

    short_code = get_short_code(original_url)

    if not short_code:
        short_code = generate_short_code()

        while short_code_exists(short_code):
            short_code = generate_short_code()

        save_url(short_code, original_url)

    short_url = request.host_url + short_code

    return f'''
        <h2>Your URL is shortened!</h2>
        <p>Your short URL:</p>
        <a href="{short_url}">{short_url}</a>
    '''


@app.route('/api/shorten', methods=['POST'])
def api_shorten():

    data = request.get_json(silent=True)

    if not data or not data.get('original_url'):
        return jsonify({
            "error": "Please provide an original URL"
        }), 400

    original_url = data['original_url'].strip()

    if not is_valid_url(original_url):
        return jsonify({
            "error": "Invalid URL"
        }), 400

    short_code = get_short_code(original_url)

    if not short_code:
        short_code = generate_short_code()

        while short_code_exists(short_code):
            short_code = generate_short_code()

        save_url(short_code, original_url)

    short_url = request.host_url + short_code

    return jsonify({
        "original_url": original_url,
        "short_code": short_code,
        "short_url": short_url
    }), 201



@app.route('/<short_code>')
def redirect_url(short_code):
    original_url = get_original_url(short_code)

    if original_url:
        return redirect(original_url)

    return "Short URL not found!", 404

if __name__ == '__main__':
    app.run(debug=True)