from django.shortcuts import render
from django.http import Http404


RESOURCES = [
    {
        'id': 1,
        'slug': 'introduction-to-computing',
        'title': 'Introduction to Computing',
        'category': 'Fundamentals',
        'summary': 'Understand the basic concepts of computers and computing systems.',
        'description': 'An introduction to computing science, including computers, hardware, software and digital information.',
        'content': 'Computing is the study of computers and computational systems. It includes understanding hardware, software, data and how computers solve problems.',
    },
    {
        'id': 2,
        'slug': 'programming-basics',
        'title': 'Programming Basics',
        'category': 'Programming',
        'summary': 'Learn programming fundamentals and problem-solving concepts.',
        'description': 'Explore basic programming concepts such as variables, data types, conditions and loops.',
        'content': 'Programming is the process of creating instructions that computers can execute. Core concepts include variables, data types, operators, conditions, loops and functions.',
    },
    {
        'id': 3,
        'slug': 'database-fundamentals',
        'title': 'Database Fundamentals',
        'category': 'Database',
        'summary': 'Discover how databases store and organize information.',
        'description': 'Learn about database concepts, tables, records and basic SQL operations.',
        'content': 'A database is an organized collection of information. Database management systems help users store, retrieve, update and manage data efficiently.',
    },
    {
        'id': 4,
        'slug': 'web-development-basics',
        'title': 'Web Development Basics',
        'category': 'Web Development',
        'summary': 'Explore the technologies used to build websites.',
        'description': 'Understand the fundamentals of HTML, CSS and JavaScript.',
        'content': 'Web development involves creating websites and web applications. HTML structures content, CSS styles pages and JavaScript adds interactive behaviour.',
    },
]


def home(request):
    regions = [
        {'name': 'Asia', 'slug': 'asia'},
        {'name': 'Africa', 'slug': 'africa'},
        {'name': 'Europe', 'slug': 'europe'},
        {'name': 'North America', 'slug': 'north-america'},
        {'name': 'South America', 'slug': 'south-america'},
        {'name': 'Oceania', 'slug': 'oceania'},
    ]

    return render(request, 'home.html', {
        'regions': regions,
    })


def browse_resources(request):
    return render(request, 'resources.html', {
        'resources': RESOURCES,
    })


def resource_detail(request, slug):
    resource = next(
        (item for item in RESOURCES if item['slug'] == slug),
        None
    )

    if resource is None:
        raise Http404('Resource not found')

    return render(request, 'resource_detail.html', {
        'resource': resource,
    })