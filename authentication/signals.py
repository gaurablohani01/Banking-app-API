from transfer_money.models import Account
from django.db.models.signals import post_save
from django.dispatch import receiver
import random
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def create_user(sender, instance, created , **kwargs):
    if created:
        random_acc= ''.join([str(random.randint(0, 9)) for _ in range(12)]) 
        Account.objects.create(user = instance, account_number=random_acc)
