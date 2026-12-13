from django.conf.urls import *
from django.views.generic import TemplateView

from views import homepage, discussions, membre, savoirs, contact,event_inscription,mention

from timelinejs.views import TimelineView
from timelinejs.models import TimelineEvent



urlpatterns = [
    url(r'^$', homepage, name='homepage'),
    url(r'^solutions-entrepreneur$', discussions, name='discussions'),
    url(r'^(?P<pk>\d+)/$', TimelineView.as_view(), name='timelineview'),
    url(r'^ckeditor/', include('ckeditor_uploader.urls')),
    url(r'^membre$', membre, name='membre'),
    url(r'^mention$', mention, name='mention'),


    # url(r'^savoirs$', savoirs, name='savoirs'),

    url(r'^contact$', contact, name='contact'),
    url(r'^contact/merci$', TemplateView.as_view(template_name='contact_merci.html')),
    url(r'^event/(?P<pk>\d+)/inscription$', event_inscription , name="event"),



]
