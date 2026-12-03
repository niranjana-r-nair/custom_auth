from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.core.mail import send_mail


@receiver(post_save, sender=User)
def send_email(sender, instance, created, **kwargs):

    if created:
        # send_mail('Registration Successful','Hello, your account has been created successfully!','niranjana.r.nair27@gmail.com',
        #     [instance.email],
        #     fail_silently=False
        # )
        # Download the helper library from https://www.twilio.com/docs/python/install
        import os
        from twilio.rest import Client
        from dotenv import load_dotenv


        load_dotenv()

        account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        auth_token = os.getenv("TWILIO_AUTH_TOKEN")

        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+918075486448",
            from_="+17372508034",
            body="sms_appointment_reminders",
        )

        print(message.sid)