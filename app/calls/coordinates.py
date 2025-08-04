import requests
from flask import jsonify


def get_request(url=str, params=dict):
    # handles request to API. 
    responses = requests.get(url=url, params=params)
    return responses.json()


def get_coords(street, zip): 
    params = {
        'zip': zip,
        'street': street.replace(' ','+'),
        'benchmark': 'Public_AR_Current',
        'format':'json'
        }
    url = 'https://geocoding.geo.census.gov/geocoder/locations/address'

    results = get_request(url, params)
    if results['result']['addressMatches'] == []:
        return f"Address not found", 400
    else: 
        lat_long = {}
        lat_long['long'] = results['result']['addressMatches'][0]['coordinates']['x']
        lat_long['lat'] = results['result']['addressMatches'][0]['coordinates']['y']
        return lat_long
