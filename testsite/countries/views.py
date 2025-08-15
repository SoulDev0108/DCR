from django.http import JsonResponse
from django.db.models import Count, Sum
from countries.models import Region


def stats(request):
    # Get regions with country count and total population
    regions_data = Region.objects.annotate(
        number_countries=Count('countries'),
        total_population=Sum('countries__population')
    ).values('name', 'number_countries', 'total_population')
    
    # Convert to list and handle None values for population
    regions_list = []
    for region in regions_data:
        regions_list.append({
            'name': region['name'],
            'number_countries': region['number_countries'],
            'total_population': region['total_population'] or 0
        })
    
    response = {"regions": regions_list}
    return JsonResponse(response)
