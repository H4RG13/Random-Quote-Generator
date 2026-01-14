# Random Quote Generator

A beautiful Flask web application that displays a random motivational quote on each page refresh.

## Features

- 🎨 Modern, responsive UI with gradient design
- 📱 Mobile-friendly layout
- 🔄 Get new quotes with one click
- 👤 Quote attribution to original authors
- 🚀 API endpoint for quote data (`/api/quote`)
- ⚡ Fast and lightweight

## Requirements

- Python 3.7+
- Flask

## Installation

1. Clone or download this project
2. Install Flask:
   ```bash
   pip install flask
   ```

## Running the Application

1. Navigate to the project directory
2. Run the Flask app:
   ```bash
   python app.py
   ```
3. Open your browser and go to `http://localhost:5000`

## Project Structure

```
.
├── app.py              # Main Flask application
├── README.md           # This file
└── templates/
    └── index.html      # HTML template with styling
```

## API Usage

Get a random quote as JSON:
```bash
curl http://localhost:5000/api/quote
```

Response:
```json
{
  "text": "Believe you can and you're halfway there.",
  "author": "Theodore Roosevelt"
}
```

## Future Improvements

- Add database support for quotes
- Implement user favorites
- Add quote categories
- Share quotes on social media
- Add search functionality

## License

MIT License
