from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from .models import Cat, Diet, Medication, MedicalHistory
from .forms import CatForm, DietForm, MedicationForm, MedicalHistoryForm
from .permissions import caregiver_required, is_caregiver


# Create your views here.
def cat_gallery(request):
    cats = Cat.objects.all()

    context = {
        "cats": cats,
        "is_caregiver": is_caregiver(request.user),
    }
    
    return render(request, 'cats/cat_gallery.html', context) 

def cat_detail(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    diet = getattr(cat, 'diet', None)
    medications = cat.medications.filter(active=True)
    history = cat.medical_history.all()
    inactive_medications = cat.medications.filter(active=False)
    show_inactive = request.GET.get('show_inactive') == '1'

    context = {
        'cat': cat,
        'diet': diet,
        'medications': medications,
        'history': history,
        'inactive_medications':inactive_medications,
        'show_inactive':show_inactive,
        'is_caregiver': is_caregiver(request.user),
    }
    return render(request, 'cats/cat_detail.html', context)

@caregiver_required
def add_cat(request):
    if request.method == 'POST':
        cat_form = CatForm(request.POST, request.FILES)
        diet_form = DietForm(request.POST)

        if cat_form.is_valid() and diet_form.is_valid():
            cat = cat_form.save(commit=False)
            cat.save()

            diet = diet_form.save(commit=False)
            diet.cat = cat
            diet.save()
            return redirect('cat_detail', cat_id=cat.id)
    else:
        cat_form = CatForm() # Forms in forms.py
        diet_form = DietForm()

    return render(request, 'cats/cat_form.html', {
        'cat_form': cat_form,
        'diet_form': diet_form,
    })

@caregiver_required
def assign_medication(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    if request.method == 'POST':
        form = MedicationForm(request.POST)
        if form.is_valid():
            med = form.save(commit=False)
            med.cat = cat
            med.save()
            return redirect('cat_detail', cat_id=cat.id)
    else:
        form = MedicationForm()

    return render(request, 'cats/assign_med.html', {
        'form': form,
        'cat': cat,
    })

@caregiver_required
def add_medical_record(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    if request.method == 'POST':
        form = MedicalHistoryForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.cat = cat
            record.save()
            return redirect('cat_detail', cat_id=cat.id)
    else:
        form = MedicalHistoryForm()

    return render(request, 'cats/add_medical_record.html', {
        'form': form,
        'cat': cat,
    })

@caregiver_required
def edit_cat(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    diet_instance = getattr(cat, 'diet', None)

    if request.method == 'POST':
        cat_form = CatForm(request.POST, request.FILES, instance=cat)
        diet_form = DietForm(request.POST, instance=diet_instance)

        if cat_form.is_valid() and diet_form.is_valid():
            cat_form.save()

            diet = diet_form.save(commit=False)
            diet.cat = cat
            diet.save()
            return redirect('cat_detail', cat_id=cat.id)
    else:
        cat_form = CatForm(instance=cat)
        diet_form = DietForm(instance=diet_instance)

    return render(request, 'cats/cat_form.html', {
        'cat_form': cat_form,
        'diet_form': diet_form,
        'cat': cat,
        'is_edit': True,
    })

@caregiver_required
@require_POST
def delete_cat(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)

    if cat.photo:
        cat.photo.delete(save=False)

    cat.delete()
    return redirect('cat_gallery')

@caregiver_required
def edit_medication(request, med_id):
    med = get_object_or_404(Medication, id=med_id)

    if request.method == 'POST':
        form = MedicationForm(request.POST, instance=med)
        if form.is_valid():
            form.save()
            return redirect('cat_detail', cat_id=med.cat.id)
    else:
        form = MedicationForm(instance=med)

    return render(request, 'cats/assign_med.html', {
        'form': form,
        'cat': med.cat,
        'medication': med,
        'is_edit': True,
    })

@caregiver_required
def edit_medical_record(request, record_id):
    record = get_object_or_404(MedicalHistory, id=record_id)

    if request.method == 'POST':
        form = MedicalHistoryForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect('cat_detail', cat_id=record.cat.id)
    else:
        form = MedicalHistoryForm(instance=record)

    return render(request, 'cats/add_medical_record.html', {
        'form': form,
        'cat': record.cat,
        'record': record,
        'is_edit': True,
    })

@caregiver_required
@require_POST
def toggle_medication(request, med_id):
    med = get_object_or_404(Medication, id=med_id)
    med.active = not med.active
    med.save()
    return redirect('cat_detail', cat_id=med.cat.id)

@caregiver_required
@require_POST
def delete_medication(request, med_id):
    med = get_object_or_404(Medication, id=med_id)
    cat_id = med.cat.id
    med.delete()
    return redirect('cat_detail', cat_id=cat_id)

@caregiver_required
@require_POST
def delete_medical_record(request, record_id):
    record = get_object_or_404(MedicalHistory, id=record_id)
    cat_id = record.cat.id
    record.delete()
    return redirect('cat_detail', cat_id=cat_id)

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            volunteer_group, _ = Group.objects.get_or_create(name="Volunteer")
            user.groups.add(volunteer_group)
            login(request, user)
            return redirect("cat_gallery")
    else:
        form = UserCreationForm()
    return render(request, "cats/register.html", {"form":form})