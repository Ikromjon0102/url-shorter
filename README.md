# URL Shortener

A simple URL shortener built with Django.

## Features

- Shorten long URLs into 6-character codes
- Redirect short URLs to original URLs
- Track click counts
- Simple web interface

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run migrations:

```bash
python manage.py migrate
```

3. Start the development server:

```bash
python manage.py runserver
```

4. Open your browser and go to `http://127.0.0.1:8000/`

## Usage

1. Enter a URL in the form
2. Click "Shorten URL"
3. Copy the generated short URL
4. Use the short URL to redirect to the original URL

## API

- `POST /api/shorten/` - Shorten a URL
  - Body: `{"url": "https://example.com"}`
  - Returns: `{"short_code": "abc123", "original_url": "https://example.com", "created": true}`
