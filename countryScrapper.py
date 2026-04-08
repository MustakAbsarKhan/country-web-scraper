import requests
import pandas as pd
from bs4 import BeautifulSoup as bs4
from numerize import numerize as num


def scrapeCountries(url):
    """
    Scrapes country data from the given URL.

    Args:
        url (str): Target webpage URL

    Returns:
        list: List of dictionaries containing country data
    """

    # Create a session object
    session = requests.Session()

    # Define headers to mimic a real browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/91.0.4472.124 Safari/537.36"
    }

    # Attach headers to session
    session.headers.update(headers)

    try:
        # Send GET request
        response = session.get(url, timeout=10)
        response.raise_for_status()
        print(f"Response Status Code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return []  # Return empty list if failed

    # Parse HTML content
    soup = bs4(response.content, "lxml")

    # Find all country containers
    country_data = soup.find_all("div", class_="country")
    print(f"Number of countries found: {len(country_data)}")

    results = []  # Store extracted data

    # Loop through each country block
    for country in country_data:

        # Safe extraction with fallback
        name_tag = country.find("h3", class_="country-name")
        capital_tag = country.find("span", class_="country-capital")
        population_tag = country.find("span", class_="country-population")
        area_tag = country.find("span", class_="country-area")

        country_name = name_tag.text.strip() if name_tag else "N/A"
        country_capital = capital_tag.text.strip() if capital_tag else "N/A"
        country_population = population_tag.text.strip() if population_tag else "0"
        country_area = area_tag.text.strip() if area_tag else "0"

        # Convert numeric values safely
        try:
            population_fmt = num.numerize(float(country_population))
        except:
            population_fmt = "N/A"

        try:
            area_fmt = num.numerize(float(country_area))
        except:
            area_fmt = "N/A"

        # Store data in dictionary
        data = {
            "Name": country_name,
            "Capital": country_capital,
            "Population": population_fmt,
            "Area_km²": area_fmt
        }

        results.append(data)

        # Print formatted output
        print(
            f"Country: {country_name}, "
            f"Capital: {country_capital}, "
            f"Population: {population_fmt}, "
            f"Area(km\u00B2): {area_fmt}"
        )

    return results


# Entry point of the script
if __name__ == "__main__":
    baseURL = "https://www.scrapethissite.com/pages/simple/"
    data = scrapeCountries(baseURL)

    # Optional: print total collected
    print(f"\nTotal records collected: {len(data)}") 

    # Optional: save to CSV
    df = pd.DataFrame(data)
    df.to_csv("scraped_countries.csv", index=False, encoding='utf-8-sig')