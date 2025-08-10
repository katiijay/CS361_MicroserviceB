from app import app
from flask import jsonify, request
from .calls.weathercall import get_weather
from urllib import error


@app.route('/geoforecast', methods=['GET'])
def get_forecast():
    # get weather for coordinates. 
    lat = request.args.get('lat')
    long = request.args.get('long')
    date = request.args.get('date')
    try:
        results = get_weather(lat, long, date)
    except error.HTTPError as err:
        return err.code
    print(jsonify(results))
    return jsonify(results)
