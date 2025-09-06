from django.shortcuts import render, get_object_or_404, redirect
from .models import Tracker, CartItem, Review
from .forms import ReviewForm
from django.db.models import F
from django.views.decorators.http import require_POST
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

def tracker_list(request):
    query = request.GET.get('q', '')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    trackers = Tracker.objects.all()

    if query:
        trackers = trackers.filter(name__icontains=query)

    if min_price:
        trackers = trackers.filter(price__gte=min_price)

    if max_price:
        trackers = trackers.filter(price__lte=max_price)

    context = {
        'trackers': trackers,
        'query': query,
        'min_price': min_price,
        'max_price': max_price
    }
    return render(request, 'store/tracker_list.html', context)

def tracker_detail(request, pk):
    tracker = get_object_or_404(Tracker, pk=pk)
    reviews = tracker.reviews.select_related('user').order_by('-created')

    form = None
    if request.user.is_authenticated:
        form = ReviewForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            review = form.save(commit=False)
            review.tracker = tracker
            review.user = request.user
            review.save()
            return redirect('tracker_detail', pk=tracker.pk)

    return render(request, 'store/tracker_detail.html', {
        'tracker': tracker,
        'reviews': reviews,
        'form': form,
    })

@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk, user=request.user)
    tracker_id = review.tracker.id
    review.delete()
    return redirect('tracker_detail', pk=tracker_id)

@login_required
def add_to_cart(request, pk):
    if request.method == "POST":
        tracker = get_object_or_404(Tracker, pk=pk)
        item, created = CartItem.objects.get_or_create(user=request.user, tracker=tracker)
        if not created:
            item.quantity = F('quantity') + 1
            item.save()
    return redirect('cart')

@login_required(login_url='login')
def cart(request):
    items = CartItem.objects.filter(user=request.user).select_related('tracker')
    total_price = sum(item.tracker.price * item.quantity for item in items)
    return render(request, 'store/cart.html', {'items': items, 'total_price': total_price})

@require_POST
def remove_from_cart(request, pk):
    CartItem.objects.filter(user=request.user, pk=pk).delete()
    return redirect('cart')