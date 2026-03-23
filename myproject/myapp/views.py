from django.shortcuts import get_object_or_404, redirect, render

from myapp.models import collage

# Create your views here.
def forms(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        collage.objects.create(
            name=name,
            age=age,
            email=email
        )
    return render(request, 'forms.html')


def table(request):
    students=collage.objects.all()
    return render(request, 'table.html',{'students':students})

def update_forms(request,id):
    students=get_object_or_404(collage,id=id)
    if request.method == "POST":
        students.name = request.POST.get('name')
        students.email = request.POST.get('email')
        students.age = request.POST.get('age')

        students.save()
        return redirect('table')


   
    return render(request, 'update_forms.html',{'students':students})

def student_delete(request, id):
    student = get_object_or_404(collage, id=id)
    student.delete()
    return redirect('table')