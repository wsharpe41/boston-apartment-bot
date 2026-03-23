# emailer.py
import smtplib
import json
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication


SEEN_PATH = "seen_listings.json"

def load_seen() -> set[str]:
    if os.path.exists(SEEN_PATH):
        with open(SEEN_PATH) as f:
            return set(json.load(f))
    return set()

def save_seen(seen: set[str]):
    with open(SEEN_PATH, "w") as f:
        json.dump(list(seen), f)

def listings_to_html(listings: list[dict]) -> str:
    rows = ""
    for l in listings:
        title = l.get("title") or "N/A"
        price = l.get("price") or "N/A"
        url = l.get("url") or "#"
        meta = l.get("meta") or ""
        rows += f"""
        <tr>
            <td><a href="{url}">{title}</a></td>
            <td>{price}</td>
            <td>{meta}</td>
        </tr>"""
    return f"""
    <html><body>
    <h2>Craigslist Listings</h2>
    <table border="1" cellpadding="6" cellspacing="0">
        <tr><th>Title</th><th>Price</th><th>Meta</th></tr>
        {rows}
    </table>
    </body></html>"""


def send_listings_email(listings: list[dict], to_address: str):
    seen = load_seen()
    new_listings = [l for l in listings if l.get("url") not in seen]

    if not new_listings:
        print("No new listings to send.")
        return

    from_address = os.environ["EMAIL_ADDRESS"]
    app_password = os.environ["EMAIL_APP_PASSWORD"]

    msg = MIMEMultipart("mixed")
    msg["Subject"] = f"Apartment Listings ({len(listings)} results)"
    msg["From"] = from_address
    msg["To"] = to_address

    # HTML body
    msg.attach(MIMEText(listings_to_html(new_listings), "html"))

    # JSON attachment
    attachment = MIMEApplication(
        json.dumps(new_listings, indent=2).encode("utf-8"),
        Name="new_listings.json"
    )
    attachment["Content-Disposition"] = 'attachment; filename="new_listings.json"'
    msg.attach(attachment)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(from_address, app_password)
        server.sendmail(from_address, to_address, msg.as_string())
        print(f"Email sent to {to_address} with {len(new_listings)} listings.")

    seen.update(l["url"] for l in new_listings if l.get("url"))
    save_seen(seen)

