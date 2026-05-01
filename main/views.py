from django.shortcuts import render, redirect
from django.http import HttpRequest

from .models import Category, News
from .forms import NewsForm


def home(request):
    categories = Category.objects.all()
    news = News.objects.all()

    context = {
        'categories': categories,
        'news': news,
        'title': "Yangiliklar"
    }
    return render(request, 'main/index.html', context)
def add_category(request: HttpRequest):
    if request.method == 'POST':
        name = request.POST.get('name')

        if name:
            Category.objects.create(name=name)
            return redirect('home')

    return render(request, 'main/add_category.html')


def news_detail(request, news_id):
    news = News.objects.get(id=news_id)
    categories = Category.objects.all()

    context = {
        'news': news,
        'categories': categories
    }
    return render(request, 'main/detail.html', context)


def news_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)

    news = News.objects.filter(category=category)

    context = {
        'categories': categories,
        'news': news,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


def add_news(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = NewsForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                news = form.save()
                return redirect('detail', news_id=news.pk)
        form = NewsForm()
        context = {
         'form': form
    }
        return render(request, 'main/add_news.html', context)
    else:
        return redirect('home')
def update_news(request, news_id: int):
    news=News.objects.get(id=news_id)

    if request.method=='POST':
        form=NewsForm(data=request.POST, files=request.FILES, instance=news)
        if form.is_valid():
            form.save()
            return redirect('detail', news_id=news.id)
    form = NewsForm(instance=news)
    context={
        'form':form
    }
    return render(request, 'main/add_news.html', context)
def delete_news(requset, news_id: int):
    news=News.objects.get(id=news_id)
    if requset.method=='POST':
        news.delete()
        return redirect('home')
    context={
        'news':news
    }
    return render(requset, 'main/confirm_delete.html', context)