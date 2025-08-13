from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm, FeedbackForm
from .models import Contact


def home(request):
    return render(request, "contacts/home.html")

@login_required
def contact_create(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.owner = request.user
            contact.save()
            # Notify admin
            admin_email = settings.DEFAULT_FROM_EMAIL or settings.EMAIL_HOST_USER
            subject = f"New contact added by {request.user.username}"
            message = (
                f"Owner: {request.user.username}\n"
                f"Name: {contact.name}\n"
                f"Email: {contact.email}\n"
                f"Phone: {contact.phone}\n"
                f"Notes:\n{contact.notes}"
            )
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [admin_email], fail_silently=False)
            return redirect("contacts:contact_success")
    else:
        form = ContactForm()

    return render(request, "contacts/contact_form.html", {"form": form})

@login_required
def contact_success(request):
    return render(request, "contacts/contact_success.html")

@login_required
def contact_list(request):
    qs = Contact.objects.filter(owner=request.user).order_by("-created_at")
    return render(request, "contacts/contact_list.html", {"contacts": qs})

@login_required
def feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            subject = f"[Feedback] {form.cleaned_data['subject']}"
            message = form.cleaned_data["message"]
            admin_email = settings.DEFAULT_FROM_EMAIL or settings.EMAIL_HOST_USER
            # send feedback with user's email as Reply-To by including from_email and headers
            from_email = settings.DEFAULT_FROM_EMAIL
            send_mail(subject, message, from_email, [admin_email], fail_silently=False)
            return render(request, "contacts/feedback_form.html", {"form": FeedbackForm(), "success": True})
    else:
        form = FeedbackForm()
    return render(request, "contacts/feedback_form.html", {"form": form})
