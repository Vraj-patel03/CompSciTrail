from django.shortcuts import render


def curriculum_home(request):
    return render(request, 'curriculum.html')