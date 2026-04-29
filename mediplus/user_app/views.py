from django.shortcuts import render,HttpResponse,redirect
from mediplus.models import*
from . models import *
from admin_app.models import doctor_details

def userprofile(request):
    user_id=request.session['uid']
    data=user_detailsss.objects.get(pk=user_id)
    return render(request,'user_profile.html',{'res':data})
   
def userprofile_update(request,id):
    data=user_detailsss.objects.get(pk=id)
    return render(request,'userprofile_update.html',{'res':data})
   
   
def userprofile_updates(request,id):
    if request.method=="POST":
        userphoto=request.FILES['userphoto']
        username=request.POST.get('username')
        useremail=request.POST.get('useremail')
        userphone=request.POST.get('userphone')
        userpassword=request.POST.get('userpassword')
        data=user_detailsss(id=id,userphoto=userphoto,username=username,useremail=useremail,userphone=userphone,userpassword=userpassword)
        data.save()
    return render(request,'userprofile_update.html')
       
def bookapp(request):
    user_id=request.session['uid']
    doc_data=doctor_details.objects.all()
    if request.method=="POST":
        patientname=request.POST.get('patientname')
        patientemail=request.POST.get('patientemail')
        patientphone=request.POST.get('patientphone')
        patientage=request.POST.get('patientage')
        patientgender=request.POST.get('patientgender')
        patientdoctor=request.POST.get('patientdoctor')
        data=appointment_details(user_id=user_id,patientname=patientname,patientemail=patientemail,patientphone=patientphone,patientage=patientage,patientgender=patientgender,patientdoctor=patientdoctor)
        data.save()
        
    return render(request,'bookappointment.html',{'res':doc_data})

def appointment_view(request):
    user_id=request.session['uid']
    data=appointment_details.objects.filter(user_id=user_id)
    return render(request,'appointment_view.html',{'res':data})

def patientdelete(request,id):
    data=appointment_details.objects.get(pk=id)
    data.delete()
    return redirect(appointment_view)

def patientupdate(request,id):
    doc_data=doctor_details.objects.all()
    data=appointment_details.objects.get(pk=id)
    return render(request,'appointment_update.html',{'res':data,'result':doc_data})

def patientupdates(request,id):
    user_id=request.session['uid']
    if request.method=="POST":
        patientname=request.POST.get('patientname')
        patientemail=request.POST.get('patientemail')
        patientphone=request.POST.get('patientphone')
        patientage=request.POST.get('patientage')
        patientgender=request.POST.get('patientgender')
        patientdoctor=request.POST.get('patientdoctor')
        data=appointment_details(id=id,user_id=user_id,patientname=patientname,patientemail=patientemail,patientphone=patientphone,patientage=patientage,patientgender=patientgender,patientdoctor=patientdoctor)
        data.save()
        return redirect(appointment_view)
    return render(request,'appointment_update.html')