---
layout: default
title: Configuration
nav_order: 3
---

# Configuration

## Database Setup

django-airports-xtd requires a spatial database backend. The recommended setup is PostgreSQL with PostGIS.

### PostgreSQL/PostGIS

```python
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": "your_database",
        "USER": "your_user",
        "PASSWORD": "your_password",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### SQLite/Spatialite (Development Only)

```python
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.spatialite",
        "NAME": "db.sqlite3",
    }
}

SPATIALITE_LIBRARY_PATH = "mod_spatialite"
```

## Required Settings

These settings are required for django-cities-xtd integration:

```python
CITIES_COUNTRY_MODEL = "cities_xtd.Country"
CITIES_CITY_MODEL = "cities_xtd.City"
```

## Airport Model

The `Airport` model includes the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `airport_id` | PositiveIntegerField | OpenFlights ID (primary key) |
| `name` | CharField(100) | Airport name |
| `iata` | CharField(3) | IATA/FAA code (e.g., "JFK") |
| `icao` | CharField(4) | ICAO code (e.g., "KJFK") |
| `altitude` | FloatField | Altitude in meters |
| `location` | PointField | GeoDjango point (SRID 4326) |
| `country` | ForeignKey | Link to cities_xtd.Country |
| `city` | ForeignKey | Link to cities_xtd.City |

## Data Source

Airport data is imported from OpenFlights:

```
https://raw.githubusercontent.com/jpatokal/openflights/master/data/airports.dat
```

The import command automatically converts altitude from feet to meters and matches airports to the nearest city within 200km.
