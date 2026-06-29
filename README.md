# basic-metar-decoder
This is my first programming project, built after learning Python and working with APIs.

A Python tool that decodes live METAR (aviation weather) data into plain English.

## What is a METAR?

METARs (Meteorological Aerodrome Reports) are internationally standardized, real-time aviation weather reports. They look like this:

`METAR KJFK 291651Z 20009KT 10SM FEW060 SCT250 28/18 A3011 RMK SLP195 T02830178`

This can't be understood without decoding it — which is what this program does.

## What it does

The program fetches live data from aviationweather.gov and decodes the various fields — wind, visibility, clouds, temperature, pressure, and more. It handles both US and international formats, and if you type an airport code that doesn't exist, it handles that gracefully too.

## How to run it

This program needs Python and the `requests` library.

Install requests with `pip install requests`, then run the program with `python3 metar.py`. Enter a four-letter airport code (e.g. `KJFK`) when prompted.

## Example

Input: `KJFK`

Output: 
Raw METAR: METAR KJFK 291651Z 20009KT 10SM FEW060 SCT250 28/18 A3011 RMK SLP195 T02830178
Airport: KJFK
Time: 16:51 UTC on day 29
Wind: from 200 degrees at 09 knots.
Visibility: 10 statute miles
Clouds: few clouds at 6000 feet
Clouds: scattered at 25000 feet
Temperature: 28 C, dew point: 18 C
Pressure: 30.11
