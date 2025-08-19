from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import ContactMessage


class HomeView(LoginRequiredMixin, View):
    login_url = 'users:login'
    redirect_field_name = 'next'

    def get(self, request):
        form = ContactForm()
        return render(request, 'contacts/index.html', {'form': form})

    def post(self, request):
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save(commit=False)
            contact_message.user = request.user
            contact_message.save()
            return redirect('contacts:messages_list')
        return render(request, 'contacts/index.html', {'form': form})


class MessagesListView(LoginRequiredMixin, View):
    login_url = 'users:login'
    redirect_field_name = 'next'

    def get(self, request):
        # admin bo‘lsa — hamma xabarlarni ko‘radi
        # oddiy foydalanuvchi — faqat o‘zining yuborganlarini
        if request.user.is_staff:
            messages_qs = ContactMessage.objects.all()
        else:
            messages_qs = ContactMessage.objects.filter(user=request.user)

        return render(
            request,
            template_name='contacts/messages_list.html',
            context={'messages': messages_qs}
        )
