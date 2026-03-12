from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, JsonResponse
from django.db.models import Q, Count
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from .models import Post, Category, Like, Bookmark, Newsletter
from .forms import PostForm, CommentForm


# ─────────────────────────────────────────
# PUBLIC HOME
# ─────────────────────────────────────────
def home_view(request):
    if request.user.is_authenticated:
        return redirect('blog:post_list')
    featured = Post.objects.filter(published=True).order_by('-views_count')[:3]
    latest   = Post.objects.filter(published=True).order_by('-created_at')[:6]
    cats     = Category.objects.annotate(post_count=Count('post')).filter(post_count__gt=0)
    return render(request, 'blog/home.html', {
        'featured_posts':   featured,
        'latest_posts':     latest,
        'categories':       cats,
        'total_posts':      Post.objects.filter(published=True).count(),
        'total_categories': Category.objects.count(),
        'total_authors':    User.objects.filter(post__published=True).distinct().count(),
    })


# ─────────────────────────────────────────
# POST LIST (FEED)
# ─────────────────────────────────────────
class PostListView(LoginRequiredMixin, ListView):
    login_url            = '/login/'
    model                = Post
    template_name        = 'blog/post_list.html'
    context_object_name  = 'posts'
    paginate_by          = 9

    def get_queryset(self):
        qs = Post.objects.filter(published=True) if self.request.user.is_superuser \
             else Post.objects.filter(author=self.request.user, published=True)
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q))
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['trending']      = Post.objects.filter(published=True).order_by('-views_count')[:5]
        ctx['search_query']  = self.request.GET.get('q', '')
        ctx['user_bookmarks'] = list(
            Bookmark.objects.filter(user=self.request.user).values_list('post_id', flat=True)
        )
        return ctx


# ─────────────────────────────────────────
# POSTS BY CATEGORY
# ─────────────────────────────────────────
class PostListByCategory(PostListView):
    def get_queryset(self):
        cat = self.kwargs.get('name', '')
        qs  = Post.objects.filter(published=True) if self.request.user.is_superuser \
              else Post.objects.filter(author=self.request.user, published=True)
        return qs.filter(category__name__iexact=cat)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['active_category'] = self.kwargs.get('name', '')
        return ctx


# ─────────────────────────────────────────
# POST DETAIL
# ─────────────────────────────────────────
class PostDetailView(LoginRequiredMixin, DetailView):
    login_url           = '/login/'
    model               = Post
    template_name       = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        qs = super().get_queryset()
        return qs if self.request.user.is_superuser else qs.filter(author=self.request.user)

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        Post.objects.filter(pk=obj.pk).update(views_count=obj.views_count + 1)
        obj.views_count += 1
        return obj

    def get_context_data(self, **kwargs):
        ctx  = super().get_context_data(**kwargs)
        post = self.object
        user = self.request.user
        ctx['comment_form']    = CommentForm()
        ctx['user_liked']      = Like.objects.filter(post=post, user=user).exists()
        ctx['user_bookmarked'] = Bookmark.objects.filter(post=post, user=user).exists()
        ctx['like_count']      = post.like_count()
        ctx['related_posts']   = Post.objects.filter(
            category=post.category, published=True
        ).exclude(pk=post.pk)[:3]
        ctx['is_owner']        = (post.author == user) or user.is_superuser
        return ctx

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.user = request.user
            c.post = self.object
            c.save()
            return HttpResponseRedirect(self.object.get_absolute_url())
        ctx = self.get_context_data(comment_form=form)
        return self.render_to_response(ctx)


# ─────────────────────────────────────────
# CREATE POST
# ─────────────────────────────────────────
class PostCreateView(LoginRequiredMixin, CreateView):
    login_url    = '/login/'
    model        = Post
    form_class   = PostForm
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# ─────────────────────────────────────────
# UPDATE POST
# ─────────────────────────────────────────
class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    login_url    = '/login/'
    model        = Post
    form_class   = PostForm
    template_name = 'blog/post_form.html'

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author or self.request.user.is_superuser

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['is_edit'] = True
        return ctx


# ─────────────────────────────────────────
# DELETE POST
# ─────────────────────────────────────────
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    login_url    = '/login/'
    model        = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url  = reverse_lazy('blog:post_list')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author or self.request.user.is_superuser


# ─────────────────────────────────────────
# BOOKMARKS
# ─────────────────────────────────────────
class BookmarkedPostsView(LoginRequiredMixin, ListView):
    login_url           = '/login/'
    model               = Post
    template_name       = 'blog/bookmarks.html'
    context_object_name = 'posts'

    def get_queryset(self):
        return Post.objects.filter(bookmarks__user=self.request.user, published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['user_bookmarks'] = list(
            Bookmark.objects.filter(user=self.request.user).values_list('post_id', flat=True)
        )
        return ctx


# ─────────────────────────────────────────
# LIKE / BOOKMARK AJAX
# ─────────────────────────────────────────
@login_required(login_url='/login/')
def toggle_like(request, pk):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
    return JsonResponse({'liked': created, 'count': post.like_count()})


@login_required(login_url='/login/')
def toggle_bookmark(request, pk):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)
    post = get_object_or_404(Post, pk=pk)
    bm, created = Bookmark.objects.get_or_create(post=post, user=request.user)
    if not created:
        bm.delete()
    return JsonResponse({'bookmarked': created})


# ─────────────────────────────────────────
# SEARCH AUTOCOMPLETE
# ─────────────────────────────────────────
@login_required(login_url='/login/')
def search_autocomplete(request):
    q = request.GET.get('q', '').strip()
    results = []
    if len(q) >= 2:
        posts   = Post.objects.filter(title__icontains=q, published=True)[:6]
        results = [{'id': p.pk, 'title': p.title} for p in posts]
    return JsonResponse({'results': results})


# ─────────────────────────────────────────
# NEWSLETTER
# ─────────────────────────────────────────
def newsletter_subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            _, created = Newsletter.objects.get_or_create(email=email)
            msg = 'Successfully subscribed!' if created else 'Already subscribed!'
            return JsonResponse({'status': 'ok' if created else 'exists', 'message': msg})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)


# ─────────────────────────────────────────
# AUTH
# ─────────────────────────────────────────
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('blog:post_list')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('blog:post_list')
    else:
        form = UserCreationForm()
    return render(request, 'blog/registration/signup.html', {'form': form})
