from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from .models import User,UserProfile
# user decorator to 


@receiver(post_save,sender=User)
def post_save_create_profile_receiver(sender,instance,created,**kwargs):
     # connect sender to receiver-user
     # as soon we the user is created is true
     print(created)
     if created:
          # create userprofile as soon as the user is created
          # auto matically create a profile
          UserProfile.objects.create(user=instance)
         #  print('user profiel is crated')
     # updated case
     else:
         try:
            profile=UserProfile.objects.get(user=instance)
            profile.save()
         except:
          #     create userprofile if profile not exist
             UserProfile.objects.create(user=instance)
            #  print('prifile was not exit,but i created one')
# if user profile for user then  
# connect receiver to sender
# post_save.connect(post_save_create_profile_receiver)

# @receiver(pre_save,sender=User)
# def pre_save_profile_receiver(sender,instance,**kwargs):
#      print(instance.username,'this user is being saved')
