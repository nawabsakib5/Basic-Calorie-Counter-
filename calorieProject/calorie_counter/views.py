from django.shortcuts import render, redirect, get_object_or_404
from .forms import CalorieForm
from .models import FoodItem


def home(request):
    items = FoodItem.objects.all()
    total_calories = sum(item.calories for item in items)

    if request.method == "POST":
        form = CalorieForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            calories = form.cleaned_data['calories']
            FoodItem.objects.create(name=name, calories=calories)
            return redirect('home')
    else:
        form = CalorieForm()

    return render(request, 'home.html', {
        'form': form,
        'items': items,
        'total_calories': total_calories,
    })


# ✅ VIEW (Details)
def view_item(request, pk):
    item = get_object_or_404(FoodItem, pk=pk)
    return render(request, 'view_item.html', {'item': item})


# ✅ EDIT (Update)
def edit_item(request, pk):
    item = get_object_or_404(FoodItem, pk=pk)

    if request.method == "POST":
        form = CalorieForm(request.POST)
        if form.is_valid():
            item.name = form.cleaned_data['name']
            item.calories = form.cleaned_data['calories']
            item.save()
            return redirect('home')
    else:
        form = CalorieForm(initial={'name': item.name, 'calories': item.calories})

    return render(request, 'edit_item.html', {'form': form, 'item': item})


# ✅ DELETE (already had this)
def delete_item(request, pk):
    item = get_object_or_404(FoodItem, pk=pk)
    item.delete()
    return redirect('home')
