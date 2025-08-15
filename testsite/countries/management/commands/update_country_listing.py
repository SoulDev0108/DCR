import json
import requests

from django.core.management.base import BaseCommand

from countries.models import Country, Region


class Command(BaseCommand):
    help = "Loads country data from the API."

    API_URL = "https://storage.googleapis.com/dcr-django-test/countries.json"

    def get_data(self):
        try:
            response = requests.get(self.API_URL)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            self.stdout.write(
                self.style.ERROR(f"Failed to fetch data from API: {e}")
            )
            return None

    def handle(self, *args, **options):
        data = self.get_data()
        if not data:
            return
            
        for row in data:
            region, region_created = Region.objects.get_or_create(name=row["region"])
            if region_created:
                self.stdout.write(
                    self.style.SUCCESS("Region: {} - Created".format(region))
                )
            
            # Handle topLevelDomain - convert list to comma-separated string
            top_level_domain = ""
            if row.get("topLevelDomain"):
                top_level_domain = ", ".join(row["topLevelDomain"])
            
            country, country_created = Country.objects.get_or_create(
                name=row["name"],
                defaults={
                    "alpha2Code": row["alpha2Code"],
                    "alpha3Code": row["alpha3Code"],
                    "population": row["population"],
                    "topLevelDomain": top_level_domain,
                    "capital": row.get("capital", ""),
                    "region": region,
                },
            )
            
            # Update existing country if it already exists
            if not country_created:
                country.alpha2Code = row["alpha2Code"]
                country.alpha3Code = row["alpha3Code"]
                country.population = row["population"]
                country.topLevelDomain = top_level_domain
                country.capital = row.get("capital", "")
                country.region = region
                country.save()

            self.stdout.write(
                self.style.SUCCESS(
                    "{} - {}".format(
                        country, "Created" if country_created else "Updated"
                    )
                )
            )
