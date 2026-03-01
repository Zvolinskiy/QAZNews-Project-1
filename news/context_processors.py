from .models import Category, Advertisement

def global_data(request):
    random_ads = Advertisement.objects.order_by('?')[:4]

    return {'ads': random_ads}

def get_categories(request):
    categories = Category.objects.all()
    ads = Advertisement.objects.all().order_by('?')[:4]

    return {
        'categories': categories,
        'ads': ads
    }