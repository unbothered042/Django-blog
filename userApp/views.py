from django.shortcuts import render, get_object_or_404, redirect
from blogapp.models import Blog
from django.views import generic
from .forms import SignupForm
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Profile
from .forms import UserForm, ProfileForm
from django.contrib import messages


# Create your views here.

def homeView(request):
    # username ="Paul"
    # age = 25
    # roles =[
    #     'member',
    #     'admin',
    # ]
    # return render(
    #     request, 
    #     template_name= 'index.html', 
    #     context={'name': username,'age': age, 'roles': roles})
    blogs = Blog.objects.filter(approved=True).order_by('-created_at')
    return render(request, "index.html", {"blogs": blogs})



def priceview(request):
    
    return render(request, "price.html" )


class SignupView(generic.CreateView):
    form_class= SignupForm
    success_url= reverse_lazy('login')
    template_name= "registration/signup.html"


@login_required
def profileview(request, id):
    profile = Profile.objects.get(user_id= id)
    return render(request, 'profile.html', context={'profile': profile})



@login_required
def editprofileview(request, id):
    user = get_object_or_404(User, id=id)
    profile = get_object_or_404(Profile, user_id=id)

    if request.method == "POST":
        profile_from = ProfileForm( request.POST, request.FILES, instance=profile)
        user_form = UserForm(request.POST, instance=user)

        if user_form.is_valid() and profile_from.is_valid():
            user_form.save()
            profile_from.save()

            messages.success(request, "Profile updated successfully.")

        else:
            messages.error(request, "Error occured while updating profile. Please check form")
            
        return redirect('profile', id)


    else:
        profile_from = ProfileForm(instance=profile)
        user_form = UserForm(instance=user)

        return render(request, template_name='editprofile.html', context={'user_form': user_form, 'profile_form': profile_from})
    
@login_required
def allUsersview(request):
    users = User.objects.all()
    return render(request, 'allUsers.html', context={'users': users})