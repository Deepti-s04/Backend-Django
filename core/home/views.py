from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    peoples=[
        {'name':'deepti','age':17},
        {'name':'deepti1','age':22},
        {'name':'deepti2','age':23},
        {'name':'deepti3','age':14},
        {'name':'deepti4','age':25},
        {'name':'deepti5','age':16},
        {'name':'deepti6','age':27},
        {'name':'deepti7','age':28},

    ]

    text="""Lorem ipsum dolor sit amet consectetur adipisicing elit. Atque rerum repudiandae provident nesciunt fugit ipsa ad quam natus dolor quasi aliquam rem, mollitia nulla? Aperiam ducimus rerum cupiditate, eveniet voluptatem odit. Consequatur odit nisi fugiat harum quo eveniet iste incidunt dicta quos qui. Ut quis harum in dignissimos nesciunt provident modi soluta? Minus blanditiis dolorem eum culpa velit voluptate quidem unde iure explicabo, commodi vero voluptas autem, iusto tenetur beatae maiores quod, quibusdam dolore deserunt odit nemo. Tempore ab eum praesentium ipsum, possimus ducimus nulla quam est voluptas minima reprehenderit. Consequuntur harum labore architecto quod deleniti id odio voluptate blanditiis!"""

    vegetables=["pumpkin","capsicum","tomato","brinjal","cucumber"]

    return render(request,'index.html',context={'people':peoples,'text':text , 'vegetables':vegetables,'page':'Home'})

def success(request):
    return HttpResponse("<h1>Hey this is the success page</h1>")

def about(request):
    context={'page':'About'}
    return render(request,'about.html',context)

def contact(response):
    context={'page':'Contact'}
    return render(response,'contact.html',context)