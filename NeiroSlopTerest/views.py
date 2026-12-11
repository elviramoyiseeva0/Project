from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Pin
from .forms import PinForm, PinFormForSearch

def index(request):
    form = PinForm()
    search_form = PinFormForSearch()
    pins = Pin.objects.all()

    if request.method == "POST":
        if "add_btn" in request.POST:
            if request.user.is_authenticated:
                form = PinForm(request.POST)

                if form.is_valid():
                    form.save()
                    return redirect("index")

        elif "search_btn" in request.POST:
            search_form = PinFormForSearch(request.POST)

            if search_form.is_valid():
                search = search_form.cleaned_data["search"]
                if search:
                    pins = Pin.objects.filter(
                        Q(title__contains=search) | Q(description__contains=search)
                    )

    return render(request, "NeiroSlopTerest/index.html", {
        "form": form,
        "search_form": search_form,
        "pins": pins
    })

def delete_pin(request, id):
    if request.user.is_authenticated:
        Pin.objects.filter(id=id).delete()
    return redirect("index")

def edit_pin(request, id):
    if not request.user.is_authenticated:
        return redirect("login")

    pin = Pin.objects.filter(id=id).first()
    if not pin:
        return redirect("index")

    if request.method == "POST":
        form = PinForm(request.POST, instance=pin)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = PinForm(instance=pin)

    return render(request, "NeiroSlopTerest/edit_pin.html", {
        "form": form,
        "pin": pin
    })