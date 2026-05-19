from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


EXPERIENCE = [
    {'company': 'Portfolio Website', 'role': 'Django Backend'},
    {'company': 'WAMP MySQL', 'role': 'Database Integration'},
    {'company': 'Auth System', 'role': 'Login and Signup'},
    {'company': 'Frontend UI', 'role': 'HTML CSS JavaScript'},
]

SKILLS = ['Python', 'Django', 'HTML', 'CSS', 'JavaScript', 'MySQL']

PROJECTS = [
    {
        'name': 'Django Portfolio',
        'category': 'Backend Development',
        'desc': 'A personal portfolio website powered by Django with reusable templates and local static files.',
        'image': 'gallery-img-01.jpg',
    },
    {
        'name': 'Login Signup System',
        'category': 'Authentication',
        'desc': 'A Django authentication flow that stores registered users in WAMP MySQL tables.',
        'image': 'gallery-img-02.jpg',
    },
    {
        'name': 'Responsive Landing Page',
        'category': 'Frontend Design',
        'desc': 'A clean one-page website layout built with HTML, CSS, and JavaScript for localhost.',
        'image': 'gallery-img-03.jpg',
    },
    {
        'name': 'Project Gallery',
        'category': 'Portfolio UI',
        'desc': 'A selected works section with image cards, hover states, and project descriptions.',
        'image': 'gallery-img-04.jpg',
    },
    {
        'name': 'MySQL Tables View',
        'category': 'Database',
        'desc': 'A WAMP/phpMyAdmin setup where Django auth tables can be viewed locally.',
        'image': 'gallery-img-05.jpg',
    },
    {
        'name': 'Contact Section',
        'category': 'JavaScript UI',
        'desc': 'A simple interactive contact area with buttons and smooth page navigation.',
        'image': 'gallery-img-06.jpg',
    },
]


def index(request):
    context = {
        'name': 'Pranav',
        'role': 'Python Django Developer',
        'intro': 'I build simple portfolio websites using Django for the backend and HTML, CSS, and JavaScript for the frontend.',
        'experience': EXPERIENCE,
        'skills': SKILLS,
        'projects': PROJECTS,
    }
    return render(request, 'portfolio_app/index.html', context)


def projects(request):
    return render(request, 'portfolio_app/projects.html', {'title': 'Projects', 'projects': PROJECTS})


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'portfolio_app/signup.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'portfolio_app/signup.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('portfolio_app:index')

    return render(request, 'portfolio_app/signup.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('portfolio_app:index')

        return render(request, 'portfolio_app/signin.html', {'error': 'Invalid username or password'})

    return render(request, 'portfolio_app/signin.html')


def signout(request):
    logout(request)
    return redirect('portfolio_app:index')
