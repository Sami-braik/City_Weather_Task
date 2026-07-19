from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
import database
import requests
import re 

pattern = re.compile(r'^[A-Za-z\s]+$')
url_to_get_current_weather = "https://api.open-meteo.com/v1/forecast"
url_to_get_latitude_and_longitude ="https://geocoding-api.open-meteo.com/v1/search"

class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed_url = urlparse(self.path)

        if parsed_url.path == "/":
            self.show_home_page()

        elif parsed_url.path == "/index.js":
            self.show_js_file()        

        elif parsed_url.path == "/weather":
            self.handle_weather_request(parsed_url)

        else:
            self.send_error(404, "Page not found")




    def show_home_page(self):
        with open("index.html", "r", encoding="utf-8") as file:
            html_content = file.read()

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(html_content.encode("utf-8"))

    def show_js_file(self):
        with open("index.js", "r", encoding="utf-8") as file:
            js_content = file.read()

        self.send_response(200)
        self.send_header("Content-type", "application/javascript")
        self.end_headers()

        self.wfile.write(js_content.encode("utf-8"))
    def send_json(self,data,status_code):
        self.send_response(status_code)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8")) 



    def validate_city(self,city):
        if city =="":
            response_data={
                "success": False,
                "message" : "City Name is required"
            }
            self.send_json(response_data,400)
            return False
        elif len(city) < 3:   
            response_data={
                "success": False,
                "message" : "City Name is too short"
            }
            self.send_json(response_data,400)
            return False
        elif not pattern.match(city):
            response_data={
                "success": False,
                "message" : "City Name should contain letters only"
            }
            self.send_json(response_data,400)
            return False
        return True 
    def is_same_city(self,api_city_name,city):
        if api_city_name.lower() != city.lower():
            response_data = {
            "success": False,
            "message": "City not found"
            }
            self.send_json(response_data,404)
            return False
        return True
     
    def check_if_results_not_exist_or_empty(self,lat_and_long_data):
        if "results" not in lat_and_long_data or len(lat_and_long_data["results"]) == 0:
            response_data = {
            "success": False,
            "message": "City not found"
            }
            self.send_json(response_data,404)
            return True
        return False    

    def get_current_weather(self,params):
        response = requests.get(url_to_get_current_weather , params = params)
        weather_data = response.json()
        current_weather = weather_data["current_weather"]
        final_response={
        "temperature" : current_weather["temperature"],
        "time" : current_weather["time"]
        }
        return final_response
    
    def get_latitude_and_longitude(self,params):
            lat_and_long_response = requests.get(url_to_get_latitude_and_longitude , params = params )
            lat_and_long_data=lat_and_long_response.json()
            return lat_and_long_data
            
    def handle_weather_request(self, parsed_url):
        query_params = parse_qs(parsed_url.query)

        city = query_params.get("city", [""])[0]

        if not self.validate_city(city):
            return
            
        if database.check_if_city_exist_in_database(city):
            lat_and_long = database.get_latitude_and_longitude(city)
            latitude = lat_and_long[0]
            longitude = lat_and_long[1]
            params={
            "latitude" :latitude,
            "longitude" : longitude,
            "current_weather": "true" 
            }
        else:
            params={
                "name" : city,
                "count": 1
            }
            lat_and_long_data = self.get_latitude_and_longitude(params)
            if self.check_if_results_not_exist_or_empty(lat_and_long_data):
                return
              
            first_results = lat_and_long_data["results"][0]
            api_city_name = first_results["name"]

            if not self.is_same_city(api_city_name,city):
                return   
     
            latitude = first_results["latitude"]
            longitude = first_results["longitude"]
            database.add_city(api_city_name,latitude,longitude)
            params={
            "latitude" :latitude,
            "longitude" : longitude,
            "current_weather": "true" 
            }
        final_response = self.get_current_weather(params)
        self.send_json(final_response,200)    

server = HTTPServer(("localhost", 8000), MyServer)

print("Server is running on http://localhost:8000")

server.serve_forever()