#!/usr/bin/env python3
"""
Script to generate HTML table of planet rise and set times at Vainu Bappu Observatory.
"""

from skyfield.api import load, Topos
from datetime import datetime, timedelta
import pytz

# Vainu Bappu Observatory coordinates
latitude = 12.5767  # degrees N
longitude = 78.8266  # degrees E
elevation = 725  # meters, approximate

# Date: March 13, 2026
date = datetime(2026, 3, 13)

# Timezone: IST (Indian Standard Time, UTC+5:30)
ist = pytz.timezone('Asia/Kolkata')

# Load ephemeris
eph = load('de421.bsp')

# Planets
planets = {
    'Mercury': eph['mercury'],
    'Venus': eph['venus'],
    'Mars': eph['mars'],
    'Jupiter': eph['jupiter barycenter'],
    'Saturn': eph['saturn barycenter'],
    'Uranus': eph['uranus barycenter'],
    'Neptune': eph['neptune barycenter']
}

# Observer location
vbo = Topos(latitude_degrees=latitude, longitude_degrees=longitude, elevation_m=elevation)

#!/usr/bin/env python3
"""
Script to generate HTML table of planet rise and set times at Vainu Bappu Observatory.
"""

from skyfield.api import load, Topos
from skyfield import almanac
from datetime import datetime, timedelta
import pytz

# Vainu Bappu Observatory coordinates
latitude = 12.5767  # degrees N
longitude = 78.8266  # degrees E
elevation = 725  # meters, approximate

# Date: March 13, 2026
date = datetime(2026, 3, 13)

# Timezone: IST (Indian Standard Time, UTC+5:30)
ist = pytz.timezone('Asia/Kolkata')

# Load ephemeris
eph = load('de421.bsp')

# Planets
planets = {
    'Mercury': eph['mercury'],
    'Venus': eph['venus'],
    'Mars': eph['mars'],
    'Jupiter': eph['jupiter barycenter'],
    'Saturn': eph['saturn barycenter'],
    'Uranus': eph['uranus barycenter'],
    'Neptune': eph['neptune barycenter']
}

# Observer location
vbo = Topos(latitude_degrees=latitude, longitude_degrees=longitude, elevation_m=elevation)

# Function to find rise/set times
def find_rise_set(planet, observer, date):
    ts = load.timescale()
    t0 = ts.utc(date.year, date.month, date.day)
    t1 = ts.utc(date.year, date.month, date.day + 1)

    # Use risings_and_settings
    f = almanac.risings_and_settings(eph, planet, observer)
    times, events = almanac.find_discrete(t0, t1, f)

    rise_times = []
    set_times = []

    for t, event in zip(times, events):
        if event == 1:  # rising
            rise_times.append(t)
        elif event == 0:  # setting
            set_times.append(t)

    rise = rise_times[0] if rise_times else None
    set_ = set_times[0] if set_times else None

    return rise, set_

# Generate table
html = """
<!DOCTYPE html>
<html>
<head>
    <title>Planet Rise and Set Times at Vainu Bappu Observatory</title>
    <style>
        table {
            border-collapse: collapse;
            width: 100%;
        }
        th, td {
            border: 1px solid black;
            padding: 8px;
            text-align: left;
        }
        th {
            background-color: #f2f2f2;
        }
    </style>
</head>
<body>
    <h1>Planet Rise and Set Times at Vainu Bappu Observatory</h1>
    <p>Date: March 13, 2026</p>
    <p>Location: Latitude 12.5767° N, Longitude 78.8266° E</p>
    <table>
        <tr>
            <th>Planet</th>
            <th>Rise Time (IST)</th>
            <th>Set Time (IST)</th>
        </tr>
"""

for planet_name, planet in planets.items():
    rise, set_ = find_rise_set(planet, vbo, date)
    if rise is not None:
        rise_str = rise.utc_iso()
        rise_dt = datetime.fromisoformat(rise_str.replace('Z', '+00:00'))
        rise_ist = rise_dt.astimezone(ist).strftime('%H:%M:%S')
    else:
        rise_ist = 'N/A'
    
    if set_ is not None:
        set_str = set_.utc_iso()
        set_dt = datetime.fromisoformat(set_str.replace('Z', '+00:00'))
        set_ist = set_dt.astimezone(ist).strftime('%H:%M:%S')
    else:
        set_ist = 'N/A'
    
    html += f"""
        <tr>
            <td>{planet_name}</td>
            <td>{rise_ist}</td>
            <td>{set_ist}</td>
        </tr>
"""

html += """
    </table>
</body>
</html>
"""

print(html)