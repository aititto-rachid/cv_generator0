from django.shortcuts import render
from .forms import CVForm

def create_cv(request):
    form = CVForm()
    return render(request, 'resume/create_cv.html', {'form': form})
