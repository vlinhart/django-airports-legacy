import pytest
from django.contrib.gis.geos import Point

from airports.models import Airport


@pytest.mark.django_db
class TestAirportModel:
    def test_create_airport(self):
        """Test creating an Airport instance."""
        airport = Airport.objects.create(
            airport_id=1,
            name="Test Airport",
            iata="TST",
            icao="TEST",
            altitude=100.0,
            location=Point(-73.7781, 40.6413, srid=4326),
        )
        assert airport.airport_id == 1
        assert airport.name == "Test Airport"
        assert airport.iata == "TST"
        assert airport.icao == "TEST"
        assert airport.altitude == 100.0
        assert airport.location.x == -73.7781
        assert airport.location.y == 40.6413

    def test_airport_str(self):
        """Test Airport string representation."""
        airport = Airport.objects.create(
            airport_id=2,
            name="JFK International",
            iata="JFK",
            icao="KJFK",
            altitude=4.0,
            location=Point(-73.7781, 40.6413, srid=4326),
        )
        assert str(airport) == "JFK International"

    def test_airport_nullable_relations(self):
        """Test that country and city can be null."""
        airport = Airport.objects.create(
            airport_id=3,
            name="Unknown Airport",
            location=Point(0, 0, srid=4326),
        )
        assert airport.country is None
        assert airport.city is None

    def test_airport_ordering(self):
        """Test that airports are ordered by airport_id."""
        Airport.objects.create(
            airport_id=100,
            name="Airport B",
            location=Point(0, 0, srid=4326),
        )
        Airport.objects.create(
            airport_id=50,
            name="Airport A",
            location=Point(1, 1, srid=4326),
        )
        airports = list(Airport.objects.all())
        assert airports[0].airport_id < airports[1].airport_id

    def test_airport_blank_codes(self):
        """Test that IATA and ICAO codes can be blank."""
        airport = Airport.objects.create(
            airport_id=4,
            name="Small Airfield",
            iata="",
            icao="",
            location=Point(0, 0, srid=4326),
        )
        assert airport.iata == ""
        assert airport.icao == ""
