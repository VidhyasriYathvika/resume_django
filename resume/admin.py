from django.contrib import admin
from .models import Profile, Education, Skill, Project, Experience

admin.site.register(Profile)
admin.site.register(Education)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(Experience)
from .models import Certificate

admin.site.register(Certificate)
