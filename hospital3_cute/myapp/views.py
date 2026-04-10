from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Medicine
from .forms import MedicineForm


def lobby(request):
    """หน้า Lobby / Welcome"""
    stats = {
        'total': Medicine.objects.count(),
        'ready': Medicine.objects.filter(status='พร้อมใช้').count(),
        'low':   Medicine.objects.filter(status='ใกล้หมด').count(),
        'out':   Medicine.objects.filter(status='หมดสต็อก').count(),
    }
    return render(request, 'lobby.html', stats)


def index(request):
    query_name     = request.GET.get('name', '')
    query_category = request.GET.get('category', '')

    meds = Medicine.objects.all()
    if query_name:
        meds = meds.filter(Q(name__icontains=query_name) | Q(med_code__icontains=query_name))
    if query_category:
        meds = meds.filter(category=query_category)

    context = {
        'meds':           meds,
        'query_name':     query_name,
        'query_category': query_category,
        'total': Medicine.objects.count(),
        'ready': Medicine.objects.filter(status='พร้อมใช้').count(),
        'low':   Medicine.objects.filter(status='ใกล้หมด').count(),
        'out':   Medicine.objects.filter(status='หมดสต็อก').count(),
    }
    return render(request, 'index.html', context)


def add_medicine(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ เพิ่มรายการยาเรียบร้อยแล้ว!')
            return redirect('index')
    else:
        form = MedicineForm()
    return render(request, 'form.html', {'form': form, 'title': 'เพิ่มรายการยาใหม่'})


def edit_medicine(request, pk):
    med = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=med)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ แก้ไข {med.name} เรียบร้อยแล้ว!')
            return redirect('index')
    else:
        form = MedicineForm(instance=med)
    return render(request, 'form.html', {'form': form, 'title': f'แก้ไข: {med.name}', 'med': med})


def delete_medicine(request, pk):
    med = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        name = med.name
        med.delete()
        messages.success(request, f'🗑️ ลบ {name} เรียบร้อยแล้ว!')
        return redirect('index')
    return render(request, 'confirm_delete.html', {'med': med})


def about(request):
    context = {
        'total': Medicine.objects.count(),
        'ready': Medicine.objects.filter(status='พร้อมใช้').count(),
        'low':   Medicine.objects.filter(status='ใกล้หมด').count(),
        'out':   Medicine.objects.filter(status='หมดสต็อก').count(),
        'features': [
            'แสดงรายการยาในรูปแบบตาราง',
            'ค้นหาตามชื่อยา / รหัสยา',
            'กรองตามหมวดหมู่ยา',
            'เพิ่มรายการยาใหม่',
            'แก้ไขข้อมูลยา',
            'ลบรายการยาพร้อมยืนยัน',
            'หน้า Lobby / Welcome',
            'Admin Panel สำหรับผู้ดูแลระบบ',
        ],
    }
    return render(request, 'about.html', context)
