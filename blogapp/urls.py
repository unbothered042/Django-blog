from django.urls import path
from .views import blogview,singleBlog,addPost,addPost2,editPost,editPost2,deletePost, manage_blogs, approve_blog,delete_blog,add_comment,add_reaction

urlpatterns = [
    path("blog/", blogview, name='blog'),
    path('blog/<int:blog_id>/', singleBlog, name='single-blog'),
    path('add-post/', addPost, name="add-post"),
    path('edit-post/<int:pk>/', editPost, name="editpost"),
    path('delete-post/<int:pk>/', deletePost, name="deletepost"),
    path('add-post2/', addPost2, name="add-post2"),
    path('edit-post2/<int:blog_id>/', editPost2, name='edit-post2'),
    path('manage-blogs/', manage_blogs, name='manage-blogs'),
    path('approve-blog/<int:blog_id>/', approve_blog, name='approve-blog'),
    path('delete-blog/<int:blog_id>/', delete_blog, name='delete-blog'),
    path('blog/<int:blog_id>/react/', add_reaction, name='add-reaction'),
    path('blog/<int:blog_id>/comment/', add_comment, name='add-comment'),
]
