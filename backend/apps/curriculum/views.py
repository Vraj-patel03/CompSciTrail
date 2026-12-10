from django.shortcuts import render


def curriculum_home(request):
    regions = [
        {
            'name': 'Asia',
            'slug': 'asia',
            'description': 'Explore computing education and technology learning opportunities across Asia.',
        },
        {
            'name': 'Africa',
            'slug': 'africa',
            'description': 'Explore computing science learning opportunities across Africa.',
        },
        {
            'name': 'Europe',
            'slug': 'europe',
            'description': 'Explore computing science education and courses across Europe.',
        },
        {
            'name': 'North America',
            'slug': 'north-america',
            'description': 'Discover computing science topics and courses across North America.',
        },
        {
            'name': 'South America',
            'slug': 'south-america',
            'description': 'Explore computing education and technology courses across South America.',
        },
        {
            'name': 'Oceania',
            'slug': 'oceania',
            'description': 'Discover computing science learning opportunities across Oceania.',
        },
    ]

    courses = [
        {
            'title': 'Introduction to Computing',
            'category': 'Fundamentals',
            'description': 'Learn the basic concepts of computers, computing systems and digital technology.',
        },
        {
            'title': 'Programming Fundamentals',
            'category': 'Programming',
            'description': 'Understand programming concepts, logic, variables, conditions and loops.',
        },
        {
            'title': 'Data Structures and Algorithms',
            'category': 'Computer Science',
            'description': 'Explore data organization, problem-solving techniques and algorithms.',
        },
        {
            'title': 'Database Management',
            'category': 'Data',
            'description': 'Learn about databases, data organization and basic SQL concepts.',
        },
        {
            'title': 'Web Development',
            'category': 'Development',
            'description': 'Discover the fundamentals of building websites using web technologies.',
        },
        {
            'title': 'Computer Networks',
            'category': 'Networking',
            'description': 'Understand computer networks, communication and internet fundamentals.',
        },
    ]

    selected_slug = request.GET.get('region', 'asia')

    selected_region = next(
        (region for region in regions if region['slug'] == selected_slug),
        regions[0]
    )

    return render(request, 'curriculum.html', {
        'regions': regions,
        'selected_region': selected_region,
        'courses': courses,
    })