from django.shortcuts import render, get_object_or_404
from .models import PersonalInformation, Project


def personal_information(request):
    person = PersonalInformation.objects.first()

    return render(request, "portfolio/personal_information.html", {
        "person": person
    })


def project_list(request):
    projects = Project.objects.all()

    return render(request, "portfolio/project_list.html", {
        "projects": projects
    })


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)

    return render(request, "portfolio/project_detail.html", {
        "project": project
    })