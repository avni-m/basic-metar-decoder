#code for printing and decoding METAR data into plain english. 
import requests

code = input("Enter airport code (e.g. KJFK): ")
url = f"https://aviationweather.gov/api/data/metar?ids={code}&format=raw"
headers = {"User-Agent": "metar-decoder-learning-project"}

response = requests.get(url, headers=headers)
metar = response.text.strip()

print("Raw METAR:", metar)
chunks = metar.split()
if metar == "":
    print("Couldn't find weather for that airport. Check the code and try again.")
    exit()
if chunks[0] == "METAR" or chunks[0] == "SPECI":
    chunks = chunks[1:]
    print("Airport: "+ chunks[0])

    

#decoding the day & time
day = chunks[1][0:2]
hour = chunks[1][2:4]
minute = chunks[1][4:6]
time = hour + ":" + minute
print("Time: " + time + " UTC on day " + day )
 

#list of code meanings for cloud status
clouds_list = {
    'FEW': 'few clouds',
    'SCT':'scattered',
    'BKN': 'broken',
    'OVC':'overcast'
}

#decoding (list of weather codes ) 
weather_code = {
    'HZ':'haze',
    'BR':'mist',
    'RA':'rain',
    'FG':'fog',
    'FU':'smoke'
}



#checking each part of the METAR data and sequentially decoding it.
for chunk in chunks:
    if(chunk.endswith("KT")):
        if("G" in chunk):
            wind_direc = chunk[0:3]
            wind_speed = chunk[3:5]
            wind_gust = chunk[6:8]       
            print("Wind from "+ wind_direc + " degrees at "+ wind_speed+ " knots, gusting to " + wind_gust+ " knots." )
        else:
            wind_direc = chunk[0:3]
            wind_speed = chunk[3:5]
     
            print("Wind: "+ "from "+ wind_direc+ " degrees "+ "at "+ wind_speed+ " knots.")
    elif (chunk.startswith("A")):
        pressure = chunk[1:]
        mercury_chunk = chunk[1:3]
        hundredths_chunk = chunk[3:5]
        #ressure: 2992 (inches of mercury, hundredths)
        print("Pressure: "+ mercury_chunk+'.'+hundredths_chunk)
    elif(chunk.startswith("Q")):
        #Pressure: 1013 hPa
        print("Pressure: "+ chunk[1:]+ " hPa")
    elif chunk.endswith("SM"):
        miles = chunk[:-2]
        print("Visibility: " + miles + " statute miles")
    elif len(chunk) == 4 and chunk.isdigit():
        if chunk == "9999":
            print("Visibility: 10 km or more")
        else:
            print("Visibility: " + chunk + " metres")

    elif("/" in chunk):
        temp_split = chunk.split('/')
        temp = temp_split[0]
        dew = temp_split[1]
        print("Temperature: "+ temp+ " C, dew point: " + dew + " C"  )
    elif chunk[0:3] in clouds_list:
        
        meaning = clouds_list[chunk[0:3]]
        height = chunk[3:6]
        height = int(height) * 100
        height = str(height)
        print("Clouds: " + meaning + " at " + height + " feet")

    elif(chunk[0:2] in weather_code):
        wc = weather_code[chunk[0:2]]
        print("Weather: " + wc)








