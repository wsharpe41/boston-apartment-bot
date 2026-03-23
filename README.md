# boston-apartment-bot

Scrapes Craigslist for Boston-area apartments and emails you the new listings.

## Setup

```bash
uv add requests beautifulsoup4
```

Set your Gmail credentials as environment variables:
```bash
export EMAIL_ADDRESS="you@gmail.com"
export EMAIL_APP_PASSWORD="xxxx xxxx xxxx xxxx"
```
Generate an app password at [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).

## Usage

```bash
uv run main.py --budget 2200 --zip_code 02144 --bedrooms 1 --bathrooms 1 --move_in_date 2026-09-01
```

| Argument | Required | Description |
|---|---|---|
| `--budget` | yes | Max monthly rent |
| `--zip_code` | yes | ZIP code to search around |
| `--bedrooms` | yes | Minimum bedrooms |
| `--bathrooms` | yes | Minimum bathrooms |
| `--move_in_date` | no | Earliest move-in date (YYYY-MM-DD) |
| `--natural_language` | no | Keyword search query |

## How it works

1. Builds a Craigslist URL from your filters and scrapes the first 3 pages
2. Filters out listings mentioning months other than your move-in month
3. Deduplicates against previously seen listings (`seen_listings.json`)
4. Emails you an HTML table of new results with a JSON attachment
