# django-airports-xtd

Django app providing airport data from [OpenFlights](http://openflights.org/). Similar approach to django-cities but for airports.

**[Documentation](https://arthanson.github.io/django-airports-xtd/)** | **[PyPI](https://pypi.org/project/django-airports-xtd/)** | **[GitHub](https://github.com/arthanson/django-airports-xtd)**

## Requirements

- Python 3.10+
- Django 5.0+
- GeoDjango with PostGIS or Spatialite
- [django-cities-xtd](https://github.com/arthanson/django-cities-xtd) >= 0.7.0

## Installation

```bash
pip install django-airports-xtd
```

Add to your `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    "django.contrib.gis",
    "cities_xtd",
    "airports",
    ...
]
```

Configure the cities model settings:

```python
CITIES_COUNTRY_MODEL = "cities_xtd.Country"
CITIES_CITY_MODEL = "cities_xtd.City"
```

Run migrations:

```bash
python manage.py migrate
```

## Usage

Import airport data from OpenFlights:

```bash
python manage.py airports
```

This will automatically import country and city data from django-cities-xtd if not already present, then import all airports.

For detailed usage examples and spatial queries, see the [documentation](https://arthanson.github.io/django-airports-xtd/usage.html).

## Model

The `Airport` model includes:

| Field | Description |
|-------|-------------|
| `airport_id` | OpenFlights ID (primary key) |
| `name` | Airport name |
| `iata` | 3-character IATA code (e.g., "JFK") |
| `icao` | 4-character ICAO code (e.g., "KJFK") |
| `altitude` | Altitude in meters |
| `location` | GeoDjango PointField (SRID 4326) |
| `country` | ForeignKey to cities_xtd.Country |
| `city` | ForeignKey to cities_xtd.City |

## Compatibility

| Python | Django 5.0 | Django 5.1 | Django 5.2 | Django 6.0 |
|--------|------------|------------|------------|------------|
| 3.10   | Yes        | Yes        | Yes        | -          |
| 3.11   | Yes        | Yes        | Yes        | -          |
| 3.12   | Yes        | Yes        | Yes        | -          |
| 3.13   | -          | Yes        | Yes        | Yes        |
| 3.14   | -          | -          | Yes        | Yes        |

## Development

See the [development documentation](https://arthanson.github.io/django-airports-xtd/development.html) for setup instructions.

### Quick Start

```bash
# Clone the repository
git clone https://github.com/arthanson/django-airports-xtd.git
cd django-airports-xtd

# Run tests
just test-quick

# Run linting
just lint
```

## License

MIT License

## Credits

- Original django-airports by [Antonio Ercole De Luca](https://github.com/eracle)
- Airport data from [OpenFlights](http://openflights.org/)
