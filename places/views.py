from django.shortcuts import render, redirect, get_object_or_404
from .models import Place
from .forms import PlaceForm
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, 'places/index.html')

@login_required
def place_list(request):
    places = Place.objects.filter(user=request.user)
    return render(request, 'places/place_list.html', {'places': places})

@login_required
def add_place(request):
    if request.method == 'POST':
        form = PlaceForm(request.POST)
        if form.is_valid():
            new_place = form.save(commit=False)
            new_place.user = request.user
            new_place.save()
            return redirect('places:place_list')
    else:
        form = PlaceForm()
    return render(request, 'places/add_place.html', {'form': form})

@login_required
def place_detail(request, pk):
    # Знаходимо місце за id або показуємо 404 помилку
    place = get_object_or_404(Place, id=pk, user=request.user)
    return render(request, 'places/place_detail.html', {'place': place})

@login_required
def get_random_place(request):
    places = list(Place.objects.filter(user=request.user))

    if not places:
        return JsonResponse({'error': 'Немає місць для вибору'})

    weighted_places = []
    for place in places:
        weighted_places.extend([place] * place.rating)

    random_place = random.choice(weighted_places)

    return JsonResponse({
        'name': random_place.name,
        'description': random_place.description if random_place.description else 'Опис відсутній',
        'type': random_place.get_type_display(),
        'location': random_place.location if random_place.location else 'Secret place👀',
        'rating': random_place.get_rating_stars(),
        'url': f'/place/{random_place.id}/'
    })