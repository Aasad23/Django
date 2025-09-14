from django.http import HttpResponse

def home(request):
    return HttpResponse("The Audi S5 is a sleek looking car.")