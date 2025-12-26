from django.shortcuts import render
from .models import Profile, Education, Skill, Project, Experience

def resume_view(request):
    context = {
        'profile': Profile.objects.first(),
        'education': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experience': Experience.objects.all(),
    }
    return render(request, 'resume/resume.html', context)


from .models import Profile, Education, Skill, Project, Experience, Certificate

def resume_view(request):
    context = {
        'profile': Profile.objects.first(),
        'education': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experience': Experience.objects.all(),
        'certificates': Certificate.objects.all(),
    }
    return render(request, 'resume/resume.html', context)



import zipfile
from django.http import HttpResponse
from .models import Profile, Certificate

def download_portfolio(request):
    response = HttpResponse(content_type='application/zip')
    response['Content-Disposition'] = 'attachment; filename=portfolio.zip'

    zip_file = zipfile.ZipFile(response, 'w')

    profile = Profile.objects.first()
    if profile and profile.resume_pdf:
        zip_file.write(profile.resume_pdf.path, 'Resume.pdf')

    for cert in Certificate.objects.all():
        if cert.certificate_file:
            zip_file.write(
                cert.certificate_file.path,
                f"Certificates/{cert.certificate_file.name.split('/')[-1]}"
            )

    zip_file.close()
    return response
