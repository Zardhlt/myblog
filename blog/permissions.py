from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import user_passes_test
from .models import Article

def user_is_article_author_or_admin(article_id_field='pk'):
    """
    装饰器：检查当前用户是否是文章作者或者管理员
    """
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            article_id = kwargs.get(article_id_field)
            article = Article.objects.get(pk=article_id)
            
            # 检查用户是否是文章作者或者超级用户（管理员）
            if request.user == article.author or request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            else:
                raise PermissionDenied("您没有权限执行此操作")
        return _wrapped_view
    return decorator

def can_user_modify_article(user, article):
    """
    检查用户是否有权限修改文章
    
    Args:
        user: 当前用户
        article: 要检查的文章
        
    Returns:
        bool: 如果用户有权限返回True，否则返回False
    """
    return user == article.author or user.is_superuser

def can_user_delete_article(user, article):
    """
    检查用户是否有权限删除文章
    
    Args:
        user: 当前用户
        article: 要检查的文章
        
    Returns:
        bool: 如果用户有权限返回True，否则返回False
    """
    return user == article.author or user.is_superuser