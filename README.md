# 🌍 Country Data Web Scraper

A simple and efficient Python web scraper that extracts country information (name, capital, population, and area) from a public website.

---

## 📌 Project Overview

This project demonstrates how to:

* Send HTTP requests using `requests`
* Parse HTML content using `BeautifulSoup`
* Extract structured data from web pages
* Handle errors gracefully
* Format large numbers for readability using `numerize`

The scraper collects country data and stores it in a structured Python list of dictionaries.

---

## 🚀 Features

* ✅ Uses `requests.Session()` for efficient connections
* ✅ Custom headers to mimic a real browser
* ✅ Error handling for network issues
* ✅ Safe data extraction (prevents crashes)
* ✅ Clean and readable output formatting
* ✅ Returns structured data for further use

---

## 🛠️ Technologies Used

* Python 3
* requests
* BeautifulSoup (bs4)
* lxml parser
* numerize
 
---

## 📂 Project Structure

```
.
├── scraper.py   # Main script
└── README.md    # Project documentation
```

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/country-scraper.git
cd country-scraper
```

2. Install dependencies:

```bash
pip install requests beautifulsoup4 lxml numerize
```

---

## ▶️ Usage

Run the script:

```bash
python scraper.py
```

---

## 🧠 How It Works

1. Creates a session with custom headers
2. Sends a GET request to the target website
3. Parses HTML using BeautifulSoup
4. Finds all country elements
5. Extracts:

   * Country name
   * Capital
   * Population
   * Area
6. Formats large numbers (e.g., 1000000 → 1M)
7. Stores results in a list of dictionaries

---

## 📊 Example Output

```
Country: Afghanistan, Capital: Kabul, Population: 38.9M, Area(km²): 652.9K
Country: Albania, Capital: Tirana, Population: 2.8M, Area(km²): 28.7K
```

---

## 📦 Returned Data Format

```python
[
    {
        "name": "Afghanistan",
        "capital": "Kabul",
        "population": "38.9M",
        "area_km2": "652.9K"
    },
    ...
]
```

---

## ⚠️ Error Handling

* Handles network failures using `try-except`
* Prevents crashes from missing HTML elements
* Returns an empty list if scraping fails

---

## 🔮 Future Improvements

* Save data to CSV/JSON file
* Add logging instead of print statements
* Implement retry mechanism
* Add pagination support
* Convert into a reusable scraping module

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 🙌 Acknowledgment

Data sourced from:
https://www.scrapethissite.com/pages/simple/

---

## 👨‍💻 Author

**Mustak Absar Khan**
GitHub: https://github.com/MustakAbsarKhan

---
