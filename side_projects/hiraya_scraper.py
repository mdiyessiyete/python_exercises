"""Export every product on hirayalabdiamonds.com to Excel.

Setup:  pip install requests openpyxl
Run:    python hiraya_scraper.py
"""
import html
import re
import time
from datetime import date

import requests
from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

BASE = "https://hirayalabdiamonds.com"

COLUMNS = [
    "Title", "Certification", "Shape", "Carat", "Clarity", "Color",
    "Price (PHP)", "Regular Price (PHP)", "Discount %", "Available",
    "Dimensions", "Polish", "Symmetry", "Type", "Report No.",
    "Certificate Link", "Video Link", "Product Link", "Image Links",
    "Variant", "SKU", "Product Type", "Vendor", "Tags",
    "Date Published", "Last Updated", "Full Description",
]

TITLE_RE = re.compile(
    r"^(?P<cert>IGI|GIA|NON-CERT)\s+(?P<shape>.*?)\s*(?P<carat>\d*\.?\d+)\s*Carat"
    r"\s+(?P<clarity>.+?)\s+Clarity\s+(?P<color>.+?)(?:\s+Color)?\s*$",
    re.IGNORECASE,
)


def get_products(session):
    """Read Shopify's public product feed, 250 products per page."""
    products, page = [], 1
    while True:
        for attempt in range(5):
            r = session.get(f"{BASE}/products.json",
                            params={"limit": 250, "page": page}, timeout=30)
            if r.status_code != 429 and r.status_code < 500:
                break
            time.sleep(5 * (attempt + 1))  # server busy: wait, then retry
        r.raise_for_status()
        batch = r.json()["products"]
        if not batch:
            return products
        products.extend(batch)
        print(f"Page {page}: {len(products)} products so far")
        page += 1
        time.sleep(1)  # be polite to the site


def to_text(body):
    body = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h\d|tr)>", "\n", body or "")
    text = html.unescape(re.sub(r"<[^>]+>", "", body)).replace("\xa0", " ")
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())


def field(text, label):
    m = re.search(rf"(?im)^{label}\s*:\s*(.+)$", text)
    return m.group(1).strip() if m else ""


def links(body, text):
    found = re.findall(r'href="([^"]+)"', body or "")
    found += re.findall(r"https?://[^\s\"'<>👈]+", text)
    return [html.unescape(u) for u in found]


def rows_for(p):
    body = p.get("body_html") or ""
    text = to_text(body)
    urls = links(body, text)
    cert_url = next((u for u in urls if "igi.org" in u or "gia.edu" in u), "")
    video_url = next((u for u in urls if "video" in u.lower() or "360" in u), "")
    report = re.search(r"[?&](?:r|reportno)=([A-Za-z0-9]+)", cert_url)
    title = p["title"].strip()
    m = TITLE_RE.match(title)
    spec = m.groupdict() if m else {}
    tags = p.get("tags", [])

    for v in p.get("variants", []):
        price = float(v["price"]) if v.get("price") else None
        regular = float(v["compare_at_price"]) if v.get("compare_at_price") else None
        on_sale = price is not None and regular and regular > price
        yield [
            title,
            spec.get("cert", "").upper(),
            spec.get("shape", "").upper(),
            float(spec["carat"]) if spec else None,
            spec.get("clarity", ""),
            spec.get("color", ""),
            price,
            regular,
            (regular - price) / regular if on_sale else None,
            "Yes" if v.get("available") else "No",
            field(text, "Dimensions"),
            field(text, "Polish"),
            field(text, "Symmetry"),
            field(text, "Type"),
            report.group(1) if report else "",
            cert_url,
            video_url,
            f"{BASE}/products/{p['handle']}?variant={v['id']}",
            "\n".join(i["src"] for i in p.get("images", [])),
            "" if v.get("title") == "Default Title" else v.get("title", ""),
            v.get("sku") or "",
            p.get("product_type", ""),
            p.get("vendor", ""),
            ", ".join(tags) if isinstance(tags, list) else tags,
            (p.get("published_at") or "")[:10],
            (p.get("updated_at") or "")[:10],
            text,
        ]


def save_excel(rows, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Diamonds"
    ws.append(COLUMNS)
    for row in rows:
        ws.append([ILLEGAL_CHARACTERS_RE.sub("", x)[:32767] if isinstance(x, str) else x
                   for x in row])

    for cell in ws[1]:
        cell.font = Font(name="Arial", bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")

    formats = {"Carat": "0.00", "Price (PHP)": "#,##0.00",
               "Regular Price (PHP)": "#,##0.00", "Discount %": "0.0%"}
    wide = {"Title": 52, "Certificate Link": 45, "Video Link": 45,
            "Product Link": 45, "Image Links": 45, "Full Description": 60}
    for i, name in enumerate(COLUMNS, 1):
        ws.column_dimensions[get_column_letter(i)].width = wide.get(name, 16)
        for (cell,) in ws.iter_rows(min_row=2, min_col=i, max_col=i):
            cell.font = Font(name="Arial")
            cell.alignment = Alignment(vertical="top")
            if name in formats:
                cell.number_format = formats[name]
            if name in ("Certificate Link", "Video Link", "Product Link") and cell.value:
                cell.hyperlink = cell.value
                cell.font = Font(name="Arial", color="0563C1", underline="single")

    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(path)


def main():
    session = requests.Session()
    session.headers["User-Agent"] = "Mozilla/5.0 (product export script)"
    products = get_products(session)
    rows = [row for p in products for row in rows_for(p)]
    if not rows:
        raise SystemExit("No products returned. The site may have changed or blocked the request.")
    path = f"hiraya_diamonds_{date.today():%Y-%m-%d}.xlsx"
    save_excel(rows, path)
    print(f"Saved {len(rows)} rows ({len(products)} products) to {path}")


if __name__ == "__main__":
    main()
