from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Advertisement

def index(request):
    hot_posts = Post.objects.filter(is_hot=True)[:4]
    latest_posts = Post.objects.all().order_by('-created_at')[:6]
    random_ads = Advertisement.objects.order_by('?')[:4]

    return render(request, 'news/index.html', {
        'hot_posts': hot_posts,
        'latest_posts': latest_posts,
        'ads': random_ads
    })

def all_news(request):
    posts = Post.objects.all().order_by('-created_at')
    random_ads = Advertisement.objects.order_by('?')[:4]

    return render(request, 'news/all-news.html', {
        'posts': posts, 
        'ads': random_ads
    })

def read_news(request, pk):
    post = get_object_or_404(Post, pk=pk)
    related_posts = Post.objects.filter(category=post.category).exclude(pk=pk).order_by('?')[:4]

    return render(request, 'news/read-news.html', {
        'post': post, 
        'related_posts': related_posts
    })

def search(request):
    query = request.GET.get('q')
    if query:
        results = Post.objects.filter(title__icontains=query) | Post.objects.filter(description__icontains=query)
        
        return render(request, 'news/search-results.html', {
            'results': results, 
            'query': query
        })
    return render(request, 'news/search.html')

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category)
    
    return render(request, 'news/news-by-category.html', {
        'category': category,
        'posts': posts
    })