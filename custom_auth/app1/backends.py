from django.contrib.auth.models import User
from django.contrib.auth.backends import BaseBackend


class EmailBackend(BaseBackend):

    def authenticate(self, request,username=None,password=None):
        u=User.objects.get(email=username)

        if u:
            if u.check_password(password):
                return u
            else:
                return None
        else:
            return None