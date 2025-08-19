from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views import View
from users.forms import CustomLoginForm, CustomRegisterForm, UserUpdateForm
from users.models import CustomUser

class RegisterPageView(View):
    def get(self, request):
        form = CustomRegisterForm()
        context = {'form':form}
        return render(request=request, template_name='register.html', context=context)

    def post(self, request):
        form = CustomRegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:login')
        context = {'form': form}
        return render(request=request, template_name='register.html', context=context)

class LoginPageView(View):
    def get(self, request):
        form = CustomLoginForm()
        context = {'form':form}
        return render(request=request, template_name='login.html', context=context)

    def post(self, request):
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request=request, user=user)
                messages.success(request=request, message=f"Xush kelibsiz {username}")
                return redirect('home')
            else:
                messages.error(request=request, message=f"Username yoki parol noto'g'ri.")
        else:
            messages.error(request=request, message="Forma noto'g'ri to'ldirilgan.")
        return render(request=request, template_name="login.html", context={'form':form})

class ProfilePageView(LoginRequiredMixin, View):
    login_url = 'users:login'
    redirect_field_name = 'next'

    def get(self, request):
        return render(request, template_name='profile.html')

class ProfileEditPage(LoginRequiredMixin, View):
    login_url = 'users:login'
    redirect_field_name = 'next'

    def get(self, request):
        user_update_form = UserUpdateForm(instance=request.user)
        context = {'form': user_update_form}
        return render(request, template_name='profile_edit.html', context=context)

    def post(self, request):
        user_update_form = UserUpdateForm(
            instance=request.user,
            data=request.POST,
            files=request.FILES
        )
        if user_update_form.is_valid():
            user_update_form.save()
            messages.success(request, "Profilingiz muvaffaqiyatli yangilandi")
            return redirect("users:profile")
        return render(request, "users/profile_edit.html", {"form": user_update_form})


class LogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.info(request, "You have successfully logged out.")
        return redirect("home")