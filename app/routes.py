from app import app
from flask import jsonify, request
from .calls.weathercall import get_weather
from .calls.coordinates import get_coords
from urllib import error

@app.route('/zipforecast', methods=['GET'])
def get_forecast():
    # get coordinates from address
    zip = request.args.get('zipcode')
    street = request.args.get('street')
    try:
        coordinates = get_coords(street, zip)
    except error.HTTPError as err:
        return err.code

    # get weather for coordinates. 
    lat = coordinates['lat']
    long = coordinates['long']
    date = request.args.get('date')
    try:
        results = get_weather(lat, long, date)
    except error.HTTPError as err:
        return err.code

    return jsonify(results)


# http://127.0.0.1:5000/zipforecast?zipcode=98110&street=7250+Bay+Hill+Rd&date=20250812