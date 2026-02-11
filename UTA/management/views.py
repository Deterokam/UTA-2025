from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from .form import *
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.http import HttpResponse , HttpResponseRedirect
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import *
from django.template.loader import get_template, render_to_string
from xhtml2pdf import pisa
from django.core.paginator import Paginator




# Create your views here.
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("connection")
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html',{'form':form})

def connection(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user =  authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('welcom')
        else:
            messages.error(request, "Nom d'utilisateur ou Mot de passe incorrect")
    return render(request, 'connection.html')

# @login_required
def welcom(request):
    return render(request,'welcom.html')

# @login_required
def home(request):
    return render(request, 'home.html')


def index(request):
    return render(request,'index.html')

def index2(request):
    return render(request,'index2.html')

def index3(request):
    return render(request,'index3.html')

def fields(request):
    return render(request,'fields.html')
#-----------ENGINEERING FOLDER---------
#-----------begin----------------------
def engineering_department(request):
    return render(request,'engineering/engineering_department.html')

def electrical(request):
    return render(request,'engineering/electrical.html')

def energetic_system_CLASS(request):
    return render(request,'engineering/energetic_system_CLASS.html')

def energetic_system_HIST_L1(request):
    p = Paginator(energetic_system_L1.objects.all(),6)
    page = request.GET.get('page')
    historic = p.get_page(page)
    if request.method == 'POST':
        srch = request.POST['search']
        p = Paginator(energetic_system_L1.objects.filter(name__icontains=srch) | energetic_system_L1.objects.filter(lastname__icontains=srch),6) 
        page = request.GET.get('page')
        historic = p.get_page(page)
    else:
        p = Paginator(energetic_system_L1.objects.all(),6)
        page = request.GET.get('page')
        historic = p.get_page(page)
    return render(request,'engineering/energetic_system_HIST_L1.html',{'historic':historic,'compte':len(historic)})

def energetic_system_REG_L1(request):
    if request.method == "POST":
        form = energetic_systemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("energetic_system_HIST_L1")
    else:
        form = energetic_systemForm()
    return render(request,'engineering/energetic_system_REG_L1.html',{'form':form})

def energetic_system_update_L1(request,pk):
    Energetic_system_L1 = energetic_system_L1.objects.get(id=pk)
    if request.method == "POST":
        form = energetic_systemForm(request.POST, instance=Energetic_system_L1)
        if form.is_valid():
            form.save()
            return redirect("energetic_system_HIST_L1")
    else:
        form = energetic_systemForm(instance=Energetic_system_L1)
    return render(request,'engineering/energetic_system_update_L1.html',{'form':form})

def energetic_system_delete_L1(request,pk):
    if request.method == 'POST':
        Energetic_system_L1 = energetic_system_L1.objects.get(id=pk)
        Energetic_system_L1.delete()
        return HttpResponseRedirect('energetic_system_HIST_L1')


#-----------end------------------------
#-----------pdf printer----------------
def pdf_report(request):
    get_energetic_system_L1 = energetic_system_L1.objects.all()
    template_path = 'pdf_report.html'
    context = {'get_energetic_system_L1':get_energetic_system_L1}
    response = HttpResponse(content_type='application/pdf')
    response['content-disposition'] = 'filename = "energetic_system_L1_report.pdf"'
    template = get_template(template_path)
    html = template.render(context) 
    pisa_status = pisa.CreatePDF(
        html, dest=response)
    if pisa_status.err:
        return HttpResponse('we add same error <prev>'+html+'</prev>')
    return response

