---
layout: default
title: Usage
nav_order: 4
---

# Usage

## Importing Airport Data

Import airport data from OpenFlights:

```bash
python manage.py airports
```

This command will:
1. Check if country and city data exists (imports via django-cities-xtd if needed)
2. Download the latest airport data from OpenFlights
3. Create or update airport records, linking them to cities and countries

## Querying Airports

### Basic Queries

```python
from airports.models import Airport

# Get all airports
airports = Airport.objects.all()

# Find by IATA code
jfk = Airport.objects.get(iata="JFK")

# Find by ICAO code
kjfk = Airport.objects.get(icao="KJFK")

# Search by name
airports = Airport.objects.filter(name__icontains="international")
```

### Spatial Queries

```python
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance

# Find airports within 100km of a point
point = Point(-73.7781, 40.6413, srid=4326)  # JFK coordinates
nearby = Airport.objects.annotate(
    distance=Distance("location", point)
).filter(
    distance__lte=100000  # 100km in meters
).order_by("distance")

# Get airports in a specific country
us_airports = Airport.objects.filter(country__code2="US")

# Get airports in a specific city
nyc_airports = Airport.objects.filter(city__name="New York")
```

### Related Data

```python
# Access country information
airport = Airport.objects.get(iata="JFK")
print(airport.country.name)  # "United States"
print(airport.country.code2)  # "US"

# Access city information
print(airport.city.name)  # "New York"
print(airport.city.population)
```

## Admin Interface

The airport admin includes:
- List display: ID, name, IATA, ICAO, city, country
- Search fields: name, IATA, ICAO codes
- Filter by country
- Raw ID widget for city selection

Access at `/admin/airports/airport/` after registering the admin.
