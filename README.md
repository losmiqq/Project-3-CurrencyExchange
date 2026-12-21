# Project 3 — Currency Exchange

A REST API for managing currencies and exchange rates, and converting amounts between currencies.

The project demonstrates CRUD operations over HTTP, SQLite database design with foreign keys and unique indexes, manual request routing, MVC-style separation of concerns, and validation of API inputs — all built with the Python standard library, without web frameworks.

## Features

- Currency management: list, view, and create currencies.
- Exchange rates: list, view, create, and update rates.
- Currency conversion: calculate converted amounts using direct, reverse, or cross rates.
- SQLite database: stores currencies and exchange rates with foreign keys and unique indexes.
- REST API: properly named resources and HTTP status codes.
- Error handling: JSON error responses with a `message` field.
- CORS support: ready for testing with a separate frontend.
- No frameworks: implemented with `http.server` and `sqlite3`.
- Accurate money arithmetic: uses `Decimal` for currency conversion.

## API Endpoints

Method | Endpoint | Description
---|---|---
GET | `/currencies` | List all currencies
GET | `/currency/{code}` | Get a single currency
POST | `/currencies` | Create a new currency
GET | `/exchangeRates` | List all exchange rates
GET | `/exchangeRate/{pair}` | Get a specific rate by currency pair
POST | `/exchangeRates` | Create a new exchange rate
PATCH | `/exchangeRate/{pair}` | Update an existing exchange rate
GET | `/exchange?from={CODE}&to={CODE}&amount={value}` | Convert an amount

## Technologies

- Python 3
- Python standard library (`http.server`, `sqlite3`, `urllib.parse`, `json`, `decimal`)
- SQLite
- REST API design

## Requirements

- Python 3.12
- SQLite (bundled with Python)
- No third-party dependencies

## How to Run

Clone or download the repository.

Open the project directory in your terminal.

Initialize the database:

```bash
python init.py
```

Run the application:

```bash
python main.py
```

The application starts on port `9999` and is available at `http://$server_ip:9999`.

## Project Structure

```text
Project-3-Exchange-/
├── main.py
├── router.py
├── controller.py
├── model.py
├── view.py
├── get_handlers.py
├── post_handlers.py
├── patch_handler.py
├── init.py
├── frontend/
├── DataBase_PR3.db
├── .gitignore
└── README.md
```

## Module Overview

- `main.py` — Entry point of the application; starts the HTTP server.
- `router.py` — Routes incoming requests to the appropriate handler.
- `controller.py` — Handles request validation and response formatting.
- `model.py` — Database access layer: queries for currencies and exchange rates.
- `view.py` — JSON serialization and rendering of API responses.
- `get_handlers.py` — Handlers for GET endpoints.
- `post_handlers.py` — Handlers for POST endpoints.
- `patch_handler.py` — Handler for PATCH endpoints.
- `init.py` — Initializes the SQLite database and fills it with initial data.
- `frontend/` — Static files for testing the API in a browser.

## Database Schema

### Currencies

Column | Type | Description
---|---|---
ID | int | Currency ID, auto-increment, primary key
Code | varchar | Currency code, unique
FullName | varchar | Full currency name
Sign | varchar | Currency symbol

### ExchangeRates

Column | Type | Description
---|---|---
ID | int | Exchange rate ID, auto-increment, primary key
BaseCurrencyId | int | Base currency ID, foreign key to Currencies.ID
TargetCurrencyId | int | Target currency ID, foreign key to Currencies.ID
Rate | decimal(6) | Exchange rate of one base currency unit to one target currency unit

## Conversion Scenarios

The `/exchange` endpoint determines the rate using one of three scenarios:

1. Direct rate: a rate exists for the currency pair AB.
2. Reverse rate: a rate exists for the pair BA, and the inverse is calculated.
3. Cross rate: rates exist for USD-A and USD-B, and the rate is derived from them.

The resulting `convertedAmount` is rounded to two decimal places.

## Error Responses

In case of an error, the response body looks like this:

```json
{
    "message": "Currency not found"
}
```

The exact `message` depends on the error that occurred.
