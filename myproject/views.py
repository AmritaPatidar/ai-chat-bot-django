from django.shortcuts import render
from .forms import ContactForm

def index(request):
    context ={
        'user_name': 'alice',
        'account_balance': 500.50,              
        'items': [
            {'name': 'book', 'price': 100},
            {'name': 'pen', 'price': 10},
            {'name': 'notbook', 'price': 50},
           ]
    }
    return render(request, 'index.html', context)
def login(request):
    return render(request, 'login.html')
def nav(request):
    return render(request, 'nav.html')

def jinja(request):
    return render(request, 'jinja.html')
def home(request):
    return render(request, 'home.html') 

def about(request):
    return render(request, 'About.html')



def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_success')  # Ya koi thank you page
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})


def services(request):
    return render(request, 'services.html')
#
def generate(request):
    return render(request, 'generate.html')

def index(request):
    context = {
        'user_name': 'alice',
        'account_balance': 500.50,
        'items': [
            {'name': 'book', 'price': 100},
            {'name': 'pen', 'price': 10},
            {'name': 'notbook', 'price': 50},
        ]
    }
    return render(request, 'index.html', context)

