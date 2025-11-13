from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from django.contrib.auth.decorators import login_required
from .forms import ArticleForm, CommentForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponseForbidden
from .permissions import can_user_modify_article, can_user_delete_article

def index(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'blog/index.html', {'articles': articles})

def detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'blog/detail.html', {'article': article})

@login_required(login_url='/accounts/login/')
def create_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)   # 暂不保存
            article.author = request.user       # 自动绑定作者
            article.save()
            return redirect('index')
    else:
        form = ArticleForm()
    return render(request, 'blog/create.html', {'form': form})

def article_list(request):
    articles = Article.objects.select_related('author__profile').all().order_by('-created_at')
    return render(request, 'blog/article_list.html', {'articles': articles})

def article_detail(request, pk):
    article = get_object_or_404(
        Article.objects.select_related('author__profile')
        .prefetch_related('comments__author__profile'),
        pk=pk
    )
    comments = article.comments.all()
    form = CommentForm()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.save()
            return redirect('article_detail', pk=article.pk)

    # 检查用户是否有权限编辑或删除这篇文章
    can_edit = can_user_modify_article(request.user, article) if request.user.is_authenticated else False
    can_delete = can_user_delete_article(request.user, article) if request.user.is_authenticated else False

    return render(request, 'blog/article_detail.html', {
        'article': article,
        'comments': comments,
        'form': form,
        'can_edit': can_edit,
        'can_delete': can_delete
    })

@login_required(login_url='/accounts/user_login/')
def edit_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    
    # 检查权限
    if not can_user_modify_article(request.user, article):
        return HttpResponseForbidden("您没有权限编辑这篇文章")
    
    # 获取来源页面参数
    next_url = request.GET.get('next', '')
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            # 根据来源页面决定重定向位置
            if next_url:
                return redirect(next_url)
            else:
                return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm(instance=article)
    
    return render(request, 'blog/edit_article.html', {
        'form': form,
        'article': article,
        'next_url': next_url
    })

@login_required(login_url='/accounts/user_login/')
def delete_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    
    # 检查权限
    if not can_user_delete_article(request.user, article):
        return HttpResponseForbidden("您没有权限删除这篇文章")
    
    # 获取来源页面参数
    next_url = request.GET.get('next', '')
    
    if request.method == 'POST':
        article.delete()
        # 根据来源页面决定重定向位置
        if next_url:
            return redirect(next_url)
        else:
            return redirect('index')
    
    return render(request, 'blog/delete_article.html', {
        'article': article,
        'next_url': next_url
    })