from __future__ import unicode_literals
from django.db import models
from django.forms import ModelForm
from django.dispatch import receiver
from django.contrib.gis.db.models import PointField, GeoManager
from geopy.geocoders import GoogleV3
from django.contrib.gis.geos import fromstr
from django.db.models.signals import pre_save
from django.contrib.auth.models import User
from django.utils.translation import ugettext as _
from userena.models import UserenaBaseProfile

class MyProfile(UserenaBaseProfile):
    user = models.OneToOneField(User,
                                unique=True,
                                verbose_name=_('user'),
                                related_name='my_profile') #null=True

    nom_activite = models.CharField(max_length=50)
    adresse_activite = models.CharField(max_length=100)
    description = models.TextField(max_length=500, blank=True)
    website = models.URLField(max_length=200,blank=True)
    contact_mail = models.EmailField(max_length=254, blank=True)
    vip = models.BooleanField(default=0)

    gps = PointField(null=True, blank=True)
    objects = GeoManager()

    def __unicode__(self):
        return "%s %s %s %s %s %s %s" % (self.nom,self.prenom,self.nom_activite,self.adresse_activite,self.description,self.website,self.contact_mail)

    @property
    def nom(self):
        return self.user.last_name

    @property
    def prenom(self):
        return self.user.first_name

    @property
    def is_active(self):
        return bool(self.vip)

class MyProfileForm(ModelForm):
    class Meta:
        model = MyProfile
        #fields = ['user', 'nom_activite']
        exclude = ['vip']

@receiver(pre_save, sender=MyProfile)
def address_geocoding(sender,instance,**kwargs):
    try:
        geolocator = GoogleV3(api_key='AIzaSyD5xRfZ-oRSqtsfOo9Cpj-eRHT5V8BbfqA', domain='maps.googleapis.com', scheme='https', client_id=None, secret_key=None, timeout=1, proxies=None)
        location = geolocator.geocode("%s " % (instance.adresse_activite))
        # print(location.raw)
        instance.gps = fromstr('POINT(%s %s)' % (location.longitude, location.latitude))
    except:
        pass
