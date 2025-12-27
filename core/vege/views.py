from django.shortcuts import render,redirect
from .models import Reciepe


# Create your views here.

def reciepe(request):
    if request.method=="POST":
        data=request.POST
        name = request.POST.get('name')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        print(name)
        print(description)
        print(image)
        Reciepe.objects.create(
            name=name,
            description=description,
            image=image
        )
        return redirect('/reciepe/')
        
    queryset=Reciepe.objects.all()
    context={'reciepe':queryset}
    return render(request,'reciepe.html',context)