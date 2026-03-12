from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'blog'

urlpatterns = [
    # Public
    path('',        views.home_view, name='home'),
    path('login/',  auth_views.LoginView.as_view(
                        template_name='blog/registration/login.html',
                        redirect_authenticated_user=True), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('signup/', views.signup_view, name='signup'),

    # Feed
    path('feed/',                        views.PostListView.as_view(),       name='post_list'),
    path('category/<str:name>/',         views.PostListByCategory.as_view(), name='post_by_category'),

    # CRUD
    path('post/create/',                 views.PostCreateView.as_view(),  name='post_create'),
    path('post/<int:pk>/',               views.PostDetailView.as_view(),  name='post_detail'),
    path('post/<int:pk>/edit/',          views.PostUpdateView.as_view(),  name='post_edit'),
    path('post/<int:pk>/delete/',        views.PostDeleteView.as_view(),  name='post_delete'),

    # Actions
    path('post/<int:pk>/like/',          views.toggle_like,               name='toggle_like'),
    path('post/<int:pk>/bookmark/',      views.toggle_bookmark,           name='toggle_bookmark'),

    # Pages
    path('bookmarks/',                   views.BookmarkedPostsView.as_view(), name='bookmarks'),

    # AJAX
    path('search/autocomplete/',         views.search_autocomplete,       name='search_autocomplete'),
    path('newsletter/subscribe/',        views.newsletter_subscribe,      name='newsletter_subscribe'),
]
