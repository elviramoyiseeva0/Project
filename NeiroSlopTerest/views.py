from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Pin
from .forms import PinForm, PinFormForSearch


def index(request):
    form = PinForm()
    search_form = PinFormForSearch()
    pins = Pin.objects.all()

    selected_category = request.GET.get("category")
    if selected_category:
        pins = pins.filter(category=selected_category)

    if request.method == "POST":
        if "add_btn" in request.POST:
            if request.user.is_authenticated:
                form = PinForm(request.POST, request.FILES)
                if form.is_valid():
                    pin = form.save(commit=False)
                    pin.author = request.user
                    pin.save()
                    return redirect("index")

        elif "search_btn" in request.POST:
            search_form = PinFormForSearch(request.POST)
            if search_form.is_valid():
                search = search_form.cleaned_data["search"]
                if search:
                    pins = Pin.objects.filter(
                        Q(title__icontains=search) | Q(description__icontains=search)
                    )

    return render(request, "NeiroSlopTerest/index.html", {
        "form": form,
        "search_form": search_form,
        "pins": pins,
        "categories": [c[0] for c in Pin.CATEGORY_CHOICES],
        "selected_category": selected_category,
    })


def pin_detail(request, title):
    pin = Pin.objects.filter(title=title).first()
    if not pin:
        return redirect("index")

    similar_pins = Pin.objects.filter(category=pin.category).exclude(id=pin.id)

    return render(request, "NeiroSlopTerest/pin_detail.html", {
        "pin": pin,
        "similar_pins": similar_pins,
    })


def edit_pin(request, title):
    if not request.user.is_authenticated:
        return redirect("login")

    pin = Pin.objects.filter(title=title).first()
    if not pin or (pin.author != request.user and not request.user.is_superuser):
        return redirect("index")

    if request.method == "POST":
        form = PinForm(request.POST, request.FILES, instance=pin)
        if form.is_valid():
            form.save()
            return redirect("pin_detail", title=pin.title)
    else:
        form = PinForm(instance=pin)

    return render(request, "NeiroSlopTerest/edit_pin.html", {
        "form": form,
        "pin": pin
    })


def delete_pin(request, title):
    if request.user.is_authenticated:
        pin = Pin.objects.filter(title=title).first()
        if pin and (pin.author == request.user or request.user.is_superuser):
            pin.delete()
    return redirect("index")