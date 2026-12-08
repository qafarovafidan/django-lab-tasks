from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Ana səhifə</h1><p>Universitet portalına xoş gəlmisiniz!</p>")

def about(request):
    return HttpResponse("<h1>Haqqımızda</h1><p>Bu səhifə layihə haqqında məlumat verir.</p>")

def contact(request):
    return HttpResponse("<h1>Əlaqə</h1><p>Bizimlə əlaqə: info@university.az</p>")