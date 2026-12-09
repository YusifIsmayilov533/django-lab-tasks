from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Laboratoriya №4: Verilənlər Bazası və Modellər</h1><p>Admin panel üçün <a href='/admin/'>/admin/</a> ünvanına keçin.</p>")

def about(request):
    return HttpResponse("<h1>Haqqımızda</h1>")

def contact(request):
    return HttpResponse("<h1>Əlaqə</h1>")