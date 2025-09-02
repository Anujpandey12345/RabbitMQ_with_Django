from django.shortcuts import render, HttpResponse
from .rabbitmq import publish_message
from django.core.mail import send_mail
# from .forms import MailForm
# Create your views here.
def index(request):
    if request.method == "POST":
        email = request.POST.get("email")
        message = request.POST.get("message")

        if email and message:
            recipient_list = [e.strip() for e in email.split(",") if e.strip()]
            send_mail(
                subject="Message from RabbitMQ Project",
                message=message,
                from_email="anujpandey61687@gmail.com",  # same as EMAIL_HOST_USER
                recipient_list=recipient_list,
                fail_silently=False,
            )
            for email in recipient_list:
                publish_message(email, message)
            return HttpResponse(f"Message sent to {', '.join(recipient_list)}")
    

    return render(request, "home/index.html")