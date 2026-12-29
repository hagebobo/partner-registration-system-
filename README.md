# Partner Registration System 🤝

A Python-based partner registration system with duplicate detection, using Supabase as the database platform. This system humorously handles the scenario where the government requires partner registration but prevents duplicate registrations with a friendly message! 😂

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)
![Supabase](https://img.shields.io/badge/Supabase-Database-orange.svg)

## Features ✨

- **Duplicate Detection**: Automatically detects if a partner has already been registered
- **Registration Tracking**: Counts how many times someone tried to register the same partner
- **REST API**: Full-featured FastAPI REST API with auto-generated documentation
- **CLI Interface**: Interactive command-line interface for easy testing
- **Supabase Integration**: Cloud-based PostgreSQL database with real-time capabilities
- **Data Validation**: Pydantic models for robust data validation

## Project Structure 📁

```
Registration/
├── src/
│   ├── __init__.py
│   ├── config.py                 # Configuration and environment variables
│   ├── database.py               # Supabase connection and initialization
│   ├── models.py                 # Pydantic data models
│   └── registration_service.py   # Core registration logic
├── main.py                       # FastAPI REST API
├── cli.py                        # Command-line interface
├── requirements.txt              # Python dependencies
├── .env.example                  # Example environment variables
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

## Prerequisites 📋

- Python 3.9 or higher
- A Supabase account (free tier available at [supabase.com](https://supabase.com))
- Git (for version control)

## Setup Instructions 🚀

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Registration
```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Supabase

1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project
3. Wait for the project to be provisioned (takes about 2 minutes)
4. Go to **Settings** → **API** to find your credentials:
   - `Project URL` (SUPABASE_URL)
   - `anon/public` key (SUPABASE_KEY)

### 5. Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env  # Windows
   cp .env.example .env    # Linux/Mac
   ```

2. Edit `.env` and add your Supabase credentials:
   ```
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_KEY=your-anon-key-here
   ```

### 6. Create the Database Table

Go to your Supabase project dashboard:
1. Click on **SQL Editor** in the left sidebar
2. Click **New Query**
3. Copy and paste this SQL:

```sql
CREATE TABLE IF NOT EXISTS partners (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(50),
    company VARCHAR(255),
    registration_count INTEGER DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_partners_email ON partners(email);
CREATE INDEX IF NOT EXISTS idx_partners_name ON partners(name);
```

4. Click **Run** or press `Ctrl+Enter`

Alternatively, you can run the CLI and select option 5 to see the SQL.

## Usage 💻

### Option 1: REST API (FastAPI)

1. Start the API server:
   ```bash
   python main.py
   ```

2. Access the API:
   - API Base URL: `http://localhost:8000`
   - Interactive Docs: `http://localhost:8000/docs`
   - Alternative Docs: `http://localhost:8000/redoc`

#### API Endpoints

- **POST** `/register` - Register a new partner
- **GET** `/partners` - Get all partners
- **GET** `/partners/{email}` - Get partner by email
- **GET** `/stats` - Get registration statistics

#### Example API Request

```bash
# Using curl
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "company": "Acme Corp"
  }'
```

```python
# Using Python requests
import requests

response = requests.post("http://localhost:8000/register", json={
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "company": "Acme Corp"
})

print(response.json())
```

### Option 2: Command-Line Interface

Run the interactive CLI:

```bash
python cli.py
```

The CLI provides the following options:
1. Register a new partner
2. Check partner by email
3. View all partners
4. View registration statistics
5. Initialize database (show SQL)
6. Exit

## How It Works 🔧

### First Registration
When you register a partner for the first time:
```
✅ Successfully registered John Doe!
```

### Duplicate Registration
When you try to register the same partner again (by email):
```
⚠️ Sorry! The person you're trying to register (John Doe) 
has been registered 2 times. Please try to register another person! 😂
```

The system:
- Checks if the email already exists in the database
- If it exists, increments the `registration_count`
- Returns a humorous message about the duplicate attempt
- Tracks all registration attempts for analytics

## Database Schema 🗄️

```sql
partners
├── id (BIGSERIAL, PRIMARY KEY)
├── name (VARCHAR(255), NOT NULL)
├── email (VARCHAR(255), UNIQUE, NOT NULL)
├── phone (VARCHAR(50), OPTIONAL)
├── company (VARCHAR(255), OPTIONAL)
├── registration_count (INTEGER, DEFAULT 1)
├── created_at (TIMESTAMPTZ, DEFAULT NOW())
└── updated_at (TIMESTAMPTZ, DEFAULT NOW())
```

## Example Responses 📤

### Successful Registration
```json
{
  "success": true,
  "message": "✅ Successfully registered John Doe!",
  "partner": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "company": "Acme Corp",
    "registration_count": 1,
    "created_at": "2026-12-29T10:00:00Z",
    "updated_at": "2026-12-29T10:00:00Z"
  },
  "is_duplicate": false
}
```

### Duplicate Registration
```json
{
  "success": false,
  "message": "⚠️ Sorry! The person you're trying to register (John Doe) has been registered 2 times. Please try to register another person! 😂",
  "partner": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "company": "Acme Corp",
    "registration_count": 2,
    "created_at": "2026-12-29T10:00:00Z",
    "updated_at": "2026-12-29T10:05:00Z"
  },
  "is_duplicate": true
}
```

## Deployment 🚀

### Deploy to Vercel

This application is ready to deploy to Vercel! See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

**Quick Deploy:**
1. Push your code to GitHub (already done ✅)
2. Go to [vercel.com](https://vercel.com) and sign in with GitHub
3. Import your repository: `partner-registration-system-`
4. Add environment variables: `SUPABASE_URL` and `SUPABASE_KEY`
5. Click Deploy!

Your API will be live at: `https://your-app.vercel.app`

## Development 🛠️

### Running Tests
```bash
# Install dev dependencies
pip install pytest pytest-asyncio httpx

# Run tests (when implemented)
pytest
```

### Code Formatting
```bash
# Install formatting tools
pip install black isort

# Format code
black .
isort .
```

## Troubleshooting 🔍

### "Missing Supabase credentials" Error
- Make sure you created the `.env` file from `.env.example`
- Verify your Supabase URL and key are correct
- Check that the `.env` file is in the project root directory

### Database Connection Issues
- Verify your Supabase project is running
- Check that your API key has the correct permissions
- Ensure your IP is not blocked by Supabase (free tier allows all IPs)

### "Table 'partners' doesn't exist" Error
- Run the SQL script in your Supabase SQL Editor
- Verify the table was created in the correct database

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

## License 📄

This project is open source and available under the MIT License.

## Credits 👏

Built with:
- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework for APIs
- [Supabase](https://supabase.com/) - Open source Firebase alternative
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation using Python type hints

---

Made with ❤️ and a sense of humor about government registration systems 😂
