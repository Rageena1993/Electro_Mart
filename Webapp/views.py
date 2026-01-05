from django.shortcuts import render, redirect
from Admin_app.models import *
from Webapp.models import User_registerationDb, ContactDb

# Create your views here.
def Home_page(request):
    categories = CategoryDb.objects.all()
    return render(request, "home.html", {'categories':categories})

def About_page(request):
    categories = CategoryDb.objects.all()
    return render(request, "about.html", {'categories':categories})

def All_products(request):
    products = ProductDb.objects.all()
    categories = CategoryDb.objects.all()
    return render(request, "all_products.html", {'products': products, 'categories':categories})

def Contact_page(request):
    categories = CategoryDb.objects.all()
    return render(request, "contact.html", {'categories':categories})

def save_contact(request):
    if request.method == "POST":
        yname = request.POST.get("name")
        ymail = request.POST.get("mail")
        ynum = request.POST.get("phone")
        sub = request.POST.get("subject")
        msg = request.POST.get("message")


        obj = ContactDb(Your_name=yname, Your_email=ymail, Your_phone=ynum, Message=sub, Subject=msg)
        obj.save()
        return redirect(Contact_page)

def Filtered_products(request, cat_name):
    products = ProductDb.objects.filter(CategoryName=cat_name)
    return render(request, "filtered_products.html", {'products': products})

def Single_product(request, pro_id):
    products = ProductDb.objects.get(id=pro_id)
    return render(request, "single_product.html", {'products': products})

def Signin_signup(request):
    return render(request, "signin_signup.html")

def save_signin_sinup(request):
    if request.method == "POST":
        usrname = request.POST.get("username")
        pswd = request.POST.get("password")
        cpswd = request.POST.get("confirm")
        mail = request.POST.get("mail")

        obj = User_registerationDb(User_name=usrname, Password=pswd, Confirm_Password=cpswd, Email=mail )
        if User_registerationDb.objects.filter(User_name=usrname).exists():
            # user name already exists..!
            return redirect(Signin_signup)
        elif User_registerationDb.objects.filter(Email=mail).exists():
            # user name already exists..!
            return redirect(Signin_signup)
        else:
            obj.save()
            return redirect(Signin_signup)

def User_login(request):
    if request.method == "POST":
        uname = request.POST.get("username")
        pswd = request.POST.get("password")
        if User_registerationDb.objects.filter(User_name=uname, Password=pswd).exists():
            request.session['Username'] = uname
            request.session['Password'] = pswd
            return redirect(Home_page)

        else:
            return redirect(Signin_signup)

    else:
        return redirect(Signin_signup)

def User_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(Home_page)

def Help_page(request):
    return render(request, "help.html")

def Support_page(request):
    return render(request, "support.html")

def Cart_page(request):
    return render(request, "cart.html")

def Checkout_page(request):
    return render(request, "check_out.html")