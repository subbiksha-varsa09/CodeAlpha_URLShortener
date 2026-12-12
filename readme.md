# URL Shortener

A Python Flask-based URL Shortener developed as part of my CodeAlpha internship.

## Features
- Converts long URLs into short URLs.
- Generates unique short codes.
- Redirects short URLs to their original websites.
- Stores URL details in a MySQL database.
- Prevents duplicate URL entries.
- Provides a REST API endpoint.
- Includes a simple web interface.
- Validates URLs before shortening.

## Technologies Used
- Python
- Flask
- MySQL
- HTML
- CSS
- JavaScript
- Thunder Client

## Installation

1. Clone the repository.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Create a `.env` file in the project folder:

   ```env
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_mysql_password
   DB_NAME=url_shortner
   ```

4. Create the required MySQL database and `urls` table.
5. Run the application:

   `python app.py`

6. Open `http://127.0.0.1:5000` in your browser.

## API Endpoint

**POST** `/api/shorten`

Example JSON request:

```json
{
  "original_url": "https://www.google.com/"
}
```

## Developed As

CodeAlpha Python Programming Internship Project.