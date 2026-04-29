from django.shortcuts import render,HttpResponse,redirect
from mediplus.models import*
from . models import*
from user_app.models import*

def user_views(request):
    data=user_detailsss.objects.all()
    return render(request,'user_views.html',{'res':data})

def userdelete(request,id):
    data=user_detailsss.objects.get(pk=id)
    data.delete()
    return redirect(user_views)

def user_update(request,id):
    data=user_detailsss.objects.get(pk=id)
    return render(request,'user_update.html',{'res':data})

def userupdates(request,id):
    if request.method=="POST":
        userphoto=request.FILES['userphoto']
        username=request.POST.get('username')
        useremail=request.POST.get('useremail')
        userphone=request.POST.get('userphone')
        userpassword=request.POST.get('userpassword')
        data=user_detailsss(id=id,userphoto=userphoto,username=username,useremail=useremail,userphone=userphone,userpassword=userpassword)
        data.save()
        return redirect(user_views)
    return render(request,'userupdate.html')


def doctor_detail(request):
    if request.method=="POST":
        doctorphoto=request.FILES['doctorphoto']
        doctorname=request.POST.get('doctorname')
        doctoremail=request.POST.get('doctoremail')
        doctorphone=request.POST.get('doctorphone')
        hours=request.POST.get('hours')
        payment=request.POST.get('payment')
        specilalisation=request.POST.get('specilalisation')
        data=doctor_details(doctorphoto=doctorphoto,doctorname=doctorname,doctoremail=doctoremail,doctorphone=doctorphone,hours=hours,payment=payment,specilalisation=specilalisation)
        data.save()
        return redirect(doctor_detail)
    return render(request,'doctor_detail.html')

def doctor_view(request):
    data=doctor_details.objects.all()
    return render(request,'doctor_view.html',{'res':data})


def doctordelete(request,id):
    data=doctor_details.objects.get(pk=id)
    data.delete()
    return redirect(doctor_view)

def doctorupdate(request,id):
    data=doctor_details.objects.get(pk=id)
    return render(request,'doctorupdate.html',{'res':data})

def doctor_update(request,id):
    if request.method=="POST":
        doctorphoto=request.FILES['doctorphoto']
        doctorname=request.POST.get('doctorname')
        doctoremail=request.POST.get('doctoremail')
        doctorphone=request.POST.get('doctorphone')
        hours=request.POST.get('hours')
        payment=request.POST.get('payment')
        specilalisation=request.POST.get('specilalisation')
        data=doctor_details(id=id,doctorphoto=doctorphoto,doctorname=doctorname,doctoremail=doctoremail,doctorphone=doctorphone,hours=hours,payment=payment,specilalisation=specilalisation)
        data.save()
        return redirect(doctor_view)
    return render(request,'doctorupdate.html')


def appointmentadmin_view(request):
    data=appointment_details.objects.all()
    return render(request,'appointmentadmin_view.html',{'res':data})
    
# Create your views here.
