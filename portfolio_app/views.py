from django.shortcuts import render


PROJECTS = [
    {
        'name': 'TaskFlow Dashboard',
        'desc': 'A clean productivity dashboard for tracking daily work, deadlines, and team updates.',
        'tech': 'Django, HTML, CSS, JavaScript',
    },
    {
        'name': 'Personal Blog',
        'desc': 'A simple publishing site with responsive pages, category filters, and readable layouts.',
        'tech': 'Python, Django, SQLite',
    },
    {
        'name': 'Weather Card',
        'desc': 'A small frontend widget that displays current conditions with a bright, accessible UI.',
        'tech': 'JavaScript, CSS',
    },
]


def index(request):
    context = {
        'name': 'Your Name',
        'role': 'Python Django Developer',
        'intro': 'I build simple, useful web experiences with Django, HTML, CSS, and JavaScript.',
        'projects': PROJECTS[:2],
        'skills': ['Python', 'Django', 'HTML', 'CSS', 'JavaScript', 'SQLite'],
    }
    return render(request, 'portfolio_app/index.html', context)


def projects(request):
    context = {
        'title': 'Projects',
        'projects': PROJECTS,
    }
    return render(request, 'portfolio_app/projects.html', context)
