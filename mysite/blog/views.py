from django.shortcuts import render, get_object_or_404
from.models import Post

def post_list(request):
    posts = Post.published.all()
    return render(request,
        'blog/post/list.html',
        {'posts': posts})

def post_detail(request, id):
    post = get_object_or_404(Post,id=id,status=Post.Status.PUBLISHED)
    return render(request,
            'blog/post/detail.html',
            {'post': post})

def about(request):
    """Vista para la página 'Acerca de'."""
    return render(request, 'blog/acerca.html')

def contact(request):
    """Vista para la página 'Contacto'."""
    return render(request, 'blog/contacto.html')