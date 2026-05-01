import csv
from playwright.sync_api import sync_playwright
from .google_places_collector import GooglePlacesCollector

class LeadCollector:
    def __init__(self, config, logger):
        self.config = config
        self.logger = logger

    def collect(self, niche: str, city: str, limit: int):
        if self.config.google_maps_api_key:
            self.logger.info('Coletando via Google Places API')
            return GooglePlacesCollector(self.config.google_maps_api_key).collect(niche, city, limit)
        self.logger.info('Sem API key. Use importação CSV ou fallback Playwright básico.')
        return self.fallback_playwright(niche, city, limit)

    def import_csv(self, path: str, niche: str, city: str):
        leads=[]
        with open(path, newline='', encoding='utf-8') as f:
            for r in csv.DictReader(f):
                leads.append({'business_name':r.get('business_name',''),'niche':niche,'city':city,'phone':r.get('phone',''),'email':r.get('email',''),'website':r.get('website',''),'source':'csv_import','status':'novo'})
        return leads

    def fallback_playwright(self, niche: str, city: str, limit: int):
        leads=[]
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto('https://www.google.com/search?q=' + f'{niche} {city}'.replace(' ','+'))
            titles = page.locator('h3').all_text_contents()
            for t in titles[:limit]:
                leads.append({'business_name':t,'niche':niche,'city':city,'phone':'','email':'','website':'','source':'playwright_fallback','status':'novo'})
            browser.close()
        return leads
