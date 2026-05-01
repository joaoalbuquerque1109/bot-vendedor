import requests

class GooglePlacesCollector:
    SEARCH_URL = 'https://maps.googleapis.com/maps/api/place/textsearch/json'

    def __init__(self, api_key: str):
        self.api_key = api_key

    def collect(self, niche: str, city: str, limit: int = 20):
        params = {'query': f'{niche} em {city}', 'key': self.api_key, 'language': 'pt-BR'}
        res = requests.get(self.SEARCH_URL, params=params, timeout=20)
        res.raise_for_status()
        data = res.json().get('results', [])[:limit]
        leads = []
        for item in data:
            leads.append({
                'business_name': item.get('name',''),
                'niche': niche,
                'city': city,
                'phone': '',
                'email': '',
                'website': '',
                'source': 'google_places_api',
                'status': 'novo'
            })
        return leads
