from django.shortcuts import render, redirect
from Admin_app.models import CategoryDb, ProductDb
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login


# Create your views here.

def Dashboard_page(request):
    categories = CategoryDb.objects.count()
    product = ProductDb.objects.count()
    return render(request, "dashboard.html", {'categories':categories, 'product':product} )

def Add_category(request):
    return render(request, "add_category.html")

def save_category(request):
    if request.method == "POST":
        catname = request.POST.get("catname")
        desc = request.POST.get("description")
        img = request.FILES.get("catimage")

        obj = CategoryDb(Category_name=catname, Description=desc, Category_Image=img)
        obj.save()
        return redirect(Add_category)

def Display_category(request):
    data = CategoryDb.objects.all()
    return render(request, "display_category.html",
                  {'data':data})

def edit_category(request, data_id):
    data = CategoryDb.objects.get(id=data_id)

    return render(request, "edit_category.html", {'data':data})



def delete_category(request, data_id):
    data = CategoryDb.objects.filter(id=data_id)
    data.delete()
    return redirect(Display_category)


def update_category(request, data_id):
    if request.method == "POST":
        catname = request.POST.get("catname")
        desc = request.POST.get("description")

        try:
            img = request.FILES['catimage']
            fs = FileSystemStorage()
            file = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file = CategoryDb.objects.get(id=data_id).Category_Image
        CategoryDb.objects.filter(id=data_id).update(Category_name=catname, Description=desc, Category_Image=file)
        return redirect(Display_category)


def Add_product(request):
    categories = CategoryDb.objects.all()
    return render(request, "add_product.html", {'categories': categories})


def display_product(request):
    data = ProductDb.objects.all()
    return render(request, "display_product.html",
                  {'data': data})



def save_product(request):
    if request.method == "POST":
        catname = request.POST.get("catname")
        proname = request.POST.get("productname")
        price = request.POST.get("price")
        sdesc = request.POST.get("shortD")
        ddesc = request.POST.get("detailedD")
        brand = request.POST.get("brand")

        img1 = request.FILES.get("img1")
        img2 = request.FILES.get("img2")
        img3 = request.FILES.get("img3")

        obj = ProductDb(CategoryName=catname, Product_Name=proname, Price=price, Short_Description=sdesc, Detailed_Description=ddesc, Brand=brand, Image1=img1, Image2=img2, Image3=img3)
        obj.save()
        return redirect(Add_product)




def edit_product(request, data_id):
    categories = CategoryDb.objects.all()
    data = ProductDb.objects.get(id=data_id)
    return render(request, "edit_product.html", {'data':data, 'categories':categories})



def delete_product(request, data_id):
    data = ProductDb.objects.filter(id=data_id)
    data.delete()
    return redirect(display_product)




def update_product(request, data_id):
    if request.method == "POST":
        catname = request.POST.get("catname")
        proname = request.POST.get("productname")
        price = request.POST.get("price")
        sdesc = request.POST.get("shortD")
        ddesc = request.POST.get("detailedD")
        brand = request.POST.get("brand")

        try:
            img1 = request.FILES['img1']
            fs = FileSystemStorage()
            file1 = fs.save(img1.name, img1)
        except MultiValueDictKeyError:
            file1 = ProductDb.objects.get(id=data_id).Image1

        try:
            img2 = request.FILES['img2']
            fs = FileSystemStorage()
            file2 = fs.save(img2.name, img2)

        except MultiValueDictKeyError:
            file2 = ProductDb.objects.get(id=data_id).Image2

        try:
            img3 = request.FILES['img3']
            fs = FileSystemStorage()
            file3 = fs.save(img3.name, img3)
        except MultiValueDictKeyError:
            file3 = ProductDb.objects.get(id=data_id).Image3

        ProductDb.objects.filter(id=data_id).update(CategoryName=catname, Product_Name=proname, Price=price, Short_Description=sdesc, Detailed_Description=ddesc, Brand=brand, Image1=file1, Image2=file2, Image3=file3)
        return redirect(display_product)


def Admin_login_page(request):
    return render(request, "admin_loginpage.html")


def Admin_login(request):
    if request.method == "POST":
        uname = request.POST.get("username")
        pswd = request.POST.get("password")
        if User.objects.filter(username__contains=uname).exists():
            data = authenticate(username=uname, password=pswd)
            if data is not None:
                login(request, data)
                request.session['Username'] = uname
                request.session['Password'] = pswd

                return redirect(Dashboard_page)
            else:
                return redirect(Admin_login_page)
        else:
            return redirect(Admin_login_page)


def Admin_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(Admin_login_page)




