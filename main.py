from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import sqlite3

from country_database import CountryDatabaseManager
from scraper import CountryScraper

app = FastAPI(
    title="Country Data PipelineAPI",
    description="API for managing and retrieving country data",
    version="1.0.0"
)

db=CountryDatabaseManager()

#request model
class Country(BaseModel):
    country_name: str = Field(min_length=1)
    capital: str = Field(min_length=1)
    population: int = Field(ge=0)
    area: float = Field(ge=0)

class CountryUpdate(BaseModel):
    capital: str|None = Field(default=None, min_length=1)
    population: int|None = Field(default=None, ge=0)
    area: float|None = Field(default=None, ge=0)

#initialize database with scraped data
@app.on_event("startup")
def startup_event():
    if not db.get_all_countries():
        scraper = CountryScraper()
        countries = scraper.scrape_countries()
        for country in countries:
            try:
                db.create_country(country)
            except sqlite3.IntegrityError:
                print(f"Country {country['country_name']} already exists in the database.")

        print(f"Inserted {len(countries)} countries into database.")

#GET: all countries
@app.get("/countries")
def get_all_countries():
    return db.get_all_countries()

#GET: single country
@app.get("/countries/{country_name}")
def get_country(country_name: str):
    country = db.get_country(country_name)
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    return country

#POST: create country
@app.post("/countries",status_code=201)
def create_country(country: Country):
    try:
        db.create_country(country.model_dump())
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Country already exists")

    return {"message": "Country created successfully","country":db.get_country(country.country_name)}  

#PUT: update country
@app.put("/countries/{country_name}")
def update_country(country_name: str, country: CountryUpdate):
    updated = db.update_country(country_name, country.model_dump())
    if not updated:
        raise HTTPException(status_code=404, detail="Country not found")
    return {"message": "Country updated successfully", "country": db.get_country(country_name)}

    
#DELETE: delete country
@app.delete("/countries/{country_name}")
def delete_country(country_name: str):
    deleted = db.delete_country(country_name)
    if not deleted:
        raise HTTPException(status_code=404, detail="Country not found")
    return {"message": "Country deleted successfully"}