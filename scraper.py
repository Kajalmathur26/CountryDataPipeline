#Extracts the first 20 countries from the website
import requests
from bs4 import BeautifulSoup

class CountryScraper:
    def __init__(self):
        self.url = "https://www.scrapethissite.com/pages/simple/"

    def scrape_countries(self):
            response = requests.get(self.url,headers={"User-Agent": "Mozilla/5.0"},
                                    timeout=30
                                    )
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            countries = []

            country_cards = soup.find_all("div", class_="country")

            # Extract the first 20 countries from the country cards
            for card in country_cards[:20]:
                name= card.find("h3", class_="country-name").get_text(strip=True)
                capital=card.find("span", class_="country-capital").get_text(strip=True)
                population=int(card.find("span", class_="country-population").get_text(strip=True).replace(",", ""))
                area=float(card.find("span", class_="country-area").get_text(strip=True))

                country ={
                     "country_name": name,
                     "capital": capital,
                     "population": population,
                     "area": area
                }
                countries.append(country)

            return countries
    
if __name__ == "__main__":
        scraper = CountryScraper()
        data = scraper.scrape_countries()
        print("\nCOUNTRY SCRAPING RESULTS")
        print("-"*50)
        print(f"Total countries scraped: {len(data)}")
        for country in data:
            print(country)