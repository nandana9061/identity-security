from django.shortcuts import render,redirect
from . models import*
from django.http import HttpResponse
from admin_app .models import OTP
from django.utils import timezone
from django.http import JsonResponse
import random

from django.core.mail import send_mail
def index(request):
    return render(request,'index.html')
def home(request):
    return render(request,'index.html')


def login(request):
    useremail = request.POST.get('useremail')
    userpassword = request.POST.get('userpassword')
    
    if useremail == 'admin@gmail.com' and userpassword == 'admin':
        request.session['adminemail'] = useremail
        request.session['admin'] = 'admin'
        return render(request,'index.html',{'status': 'admin login success'})
    
    elif user_detailsss.objects.filter(useremail=useremail,userpassword=userpassword).exists():
        user_dtls=user_detailsss.objects.get(useremail=request.POST['useremail'],userpassword=userpassword)
        if user_dtls.userpassword == request.POST['userpassword']:
            request.session['uid'] = user_dtls.id
            request.session['uname'] = user_dtls.username
            request.session['uemail'] = useremail
            request.session['user'] = 'user'
            return render(request,'index.html', {'status': 'userlogin success'})
    else:
            return render(request,'login.html', {'status': 'userlogin failed'})
        

def logout(request):
    session_keys = list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(index)
        

def register(request):
    if request.method == "POST":
        userphoto = request.FILES.get('userphoto')
        username = request.POST.get('username')
        useremail = request.POST.get('useremail')
        userphone = request.POST.get('userphone')
        userpassword = request.POST.get('userpassword')
        user_otp = request.POST.get('otp')

        otp_obj = OTP.objects.filter(email=useremail).last()

        if not otp_obj:
            return render(request, 'register.html', {'status': 'Please click Send OTP first'})

        if otp_obj.is_expired():
            return render(request, 'register.html', {'status': 'OTP Expired'})

        if otp_obj.otp != user_otp:
            return render(request, 'register.html', {'status': 'Invalid OTP'})

        # ✅ OTP correct → save user
        data = user_detailsss(
            userphoto=userphoto,
            username=username,
            useremail=useremail,
            userphone=userphone,
            userpassword=userpassword
        )
        data.save()

        otp_obj.delete()

        return redirect('login')  # Assuming login URL name is 'login', or use the path

    return render(request, 'register.html')

def about(request):
    return render(request,'about.html')


def contact(request):
    return render(request,'contact.html')


def faq(request):
    return render(request,'faq.html')


def send_otp_ajax(request):
    if request.method == "POST":
        email = request.POST.get('email')

        # Delete any existing OTP for this email
        OTP.objects.filter(email=email).delete()

        otp = str(random.randint(100000, 999999))
        OTP.objects.create(email=email, otp=otp)

        send_mail(
            'Your OTP Code',
            f'Your OTP is {otp}',
            'your_email@gmail.com',
            [email],
            fail_silently=False,
        )

        return JsonResponse({'message': 'OTP Sent'})


# Create your views here.
