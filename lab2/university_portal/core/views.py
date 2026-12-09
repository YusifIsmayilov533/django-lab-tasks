from django.http import HttpResponse

def home(request):
    html = """
    <h1>Ana Səhifə - Universitet Portalı</h1>
    <p>Django laboratoriya işi №2 uğurla işə düşdü.</p>
    <nav>
        <a href="/">Ana səhifə</a> |
        <a href="/about/">Haqqımızda</a> |
        <a href="/contact/">Əlaqə</a>
    </nav>
    """
    return HttpResponse(html)

def about(request):
    html = """
    <h1>Haqqımızda</h1>
    <p>Bu portal Müasir Proqramlaşdırma Dilləri (Django) fənni üzrə hazırlanmışdır.</p>
    <a href="/">Ana səhifəyə qayıt</a>
    """
    return HttpResponse(html)

def contact(request):
    html = """
    <h1>Əlaqə</h1>
    <p>E-poçt: info@university.edu.az | Ünvan: Bakı, Azərbaycan</p>
    <a href="/">Ana səhifəyə qayıt</a>
    """
    return HttpResponse(html)
# Create your views here.
