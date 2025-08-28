from django.contrib import messages
from django.contrib.auth import authenticate
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
from datetime import datetime
from myApp.models import Course, Portion, Subportion, Task


def login_get(request):
    return render(request,'login.html')

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    print(request.POST)
    log=authenticate(username=username,password=password)
    if log is not None:
        if log.groups.filter(name='admin'):
            return redirect('/myApp/index_get/')
        else:
            messages.error(request,'Invalid user')
            return redirect('/myApp/login_get/')
    else:
        messages.error(request, 'Invalid username and password')
        return redirect('/myApp/login_get/')

def course_get(request):
    data=Course.objects.all()
    return render(request, 'viewcourse.html',{'data':data})

def portion_get(request):
    data = Portion.objects.all()
    return render(request, 'viewportion.html',{'data':data})

def subPortion_get(request):
    data = Subportion.objects.all()
    return render(request, 'viewSubPortion.html',{'data':data})

def task_get(request):
    data=Task.objects.all()
    return render(request,'task.html',{'data':data})

def review_get(request):
    return render(request,'review.html')

def score_get(request):
    return render(request,'score.html')

def registeredUsers_get(request):
    return render(request, 'viewUsers.html')

def registeredUsers_post(request):
    return

def index_get(request):
    return render(request,'index.html')

def changePassword_get(request):
    return render(request,'changePassword.html')

def changePassword_post(request):
    return

def forgetPassword_get(request):
    return render(request,'forgetPassword.html')

def forgetPassword_post(request):
    return



def addCourse_get(request):
    return render(request,'addCourse.html')

def addCourse_post(request):
    title=request.POST['title']
    description=request.POST['description']
    logo=request.FILES['logo']

    date=datetime.now().strftime('%Y%m%d-%H%M%S')+'.jpg'
    fs=FileSystemStorage()
    fs.save(date,logo)
    path=fs.url(date)

    c=Course()
    c.title=title
    c.description=description
    c.logo=path
    c.save()

    messages.success(request,'Course added successfully')
    return redirect('/myApp/course_get/')

def editCourse_get(request,id):
    a=Course.objects.get(id=id)
    return render(request,'editCourse.html',{'data':a})

def editCourse_post(request):
    title=request.POST['title']
    description=request.POST['description']
    logo=request.POST['logo']
    id=request.POST['id']
    c = Course.objects.get(id=id)

    if 'logo' in request.FILES:
        date=datetime.now().strftime('%Y%m%d-%H%M%S')+'.jpg'
        fs = FileSystemStorage()
        fs.save(date, logo)
        path = fs.url(date)
        c.logo = path
        c.save()

    c.title = title
    c.description = description
    c.save()
    messages.success(request, 'Course edited successfully')
    return redirect('/myApp/course_get/')

def deleteCourse(request,id):
    Course.objects.get(id=id).delete()
    messages.success(request, 'Course deleted successfully')
    return redirect('/myApp/course_get/')




def addPortion_get(request):
    data=Course.objects.all()
    return render(request,'addPortion.html',{'data':data})

def addPortion_post(request):
    day_no=request.POST['day_no']
    title=request.POST['title']
    description=request.POST['description']
    id=request.POST['course']

    p=Portion()
    p.day_no=day_no
    p.title=title
    p.description=description
    p.COURSE=Course.objects.get(id=id)
    p.save()

    messages.success(request,'Portion added successfully')
    return redirect('/myApp/portion_get/')

def editPortion_get(request,id):
    data=Portion.objects.get(id=id)
    data2=Course.objects.all()
    return render(request,'editPortion.html',{'data':data,'data2':data2})

def editPortion_post(request):
    day_no = request.POST['day_no']
    title = request.POST['title']
    description = request.POST['description']
    id = request.POST['id']
    idd=request.POST['course']
    c = Portion.objects.get(id=id)

    c.day_no=day_no
    c.title=title
    c.description=description
    c.COURSE=Course.objects.get(id=idd)
    c.save()

    messages.success(request, 'Portion edited successfully')
    return redirect('/myApp/portion_get/')

def deletePortion(request,id):
    Portion.objects.get(id=id).delete()
    messages.success(request, 'Portion deleted successfully')
    return redirect('/myApp/portion_get/')



def addSubPortion_get(request):
    data = Portion.objects.all()
    return render(request,'addSubPortion.html',{'data':data})

def addSubPortion_post(request):
    title = request.POST['title']
    description = request.POST['description']
    pdf_file = request.FILES['pdf_file']

    id = request.POST['id']
    idd = request.POST['portion']

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.pdf'
    fs = FileSystemStorage()
    fs.save(date, pdf_file)
    path = fs.url(date)

    s = Subportion()
    s.title = title
    s.description = description
    s.pdf_file = path
    s.PORTION = Portion.objects.get(id=idd)
    s.save()

    messages.success(request, 'Subportion added successfully')
    return redirect('/myApp/subPortion_get/')

def editSubPortion_get(request,id):
    data=Subportion.objects.get(id=id)
    data2=Portion.objects.all()
    return render(request,'editSubPortion.html',{'data':data,'data2':data2})

def editSubPortion_post(request):
    title = request.POST['title']
    description = request.POST['description']
    id = request.POST['id']
    idd = request.POST['portion']
    s = Subportion.objects.get(id=id)

    if 'pdf_file' in request.FILES:
        pdf_file = request.FILES['pdf_file']
        date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.pdf'
        fs = FileSystemStorage()
        fs.save(date, pdf_file)
        path = fs.url(date)
        s.pdf_file= path
        s.save()

    s.title = title
    s.description = description
    s.PORTION = Portion.objects.get(id=idd)
    s.save()
    messages.success(request, 'Subportion edited successfully')
    return redirect('/myApp/subPortion_get/')

def deleteSubPortion(request,id):
    Subportion.objects.get(id=id).delete()
    messages.success(request, 'Subportion deleted successfully')
    return redirect('/myApp/subPortion_get/')


def addTask_get(request):
    data = Subportion.objects.all()
    return render(request,'addTask.html',{'data':data})

def addTask_post(request):
    task_title=request.POST["task_title"]
    description=request.POST["description"]
    subPortion=request.POST["subPortion"]
    type_of_question=request.POST["type_of_question"]
    option1=request.POST["option1"]
    option2=request.POST["option2"]
    option3=request.POST["option3"]
    correctans=request.POST["correctans"]


    t=Task()
    t.task_title=task_title
    t.description=description
    t.type_of_question=type_of_question
    t.option1=option1
    t.option2=option2
    t.option3=option3
    t.correctans=correctans
    t.SUBPORTION_id=subPortion
    t.save()

    messages.success(request, 'Task added successfully')
    return redirect('/myApp/task_get/')

def editTask_get(request,id):
    data = Task.objects.get(id=id)
    data2 = Subportion.objects.all()
    return render(request,'editTask.html',{'data':data,'data2':data2})

def editTask_post(request):
    task_title = request.POST["task_title"]
    description = request.POST["description"]
    subPortion = request.POST["subPortion"]
    type_of_question = request.POST["type_of_question"]
    option1 = request.POST["option1"]
    option2 = request.POST["option2"]
    option3 = request.POST["option3"]
    correctans = request.POST["correctans"]
    id = request.POST['id']

    t = Task.objects.get(id=id)
    t.task_title = task_title
    t.description = description
    t.type_of_question = type_of_question
    t.option1 = option1
    t.option2 = option2
    t.option3 = option3
    t.correctans = correctans
    t.SUBPORTION_id = subPortion
    t.save()

    messages.success(request, 'Task edited successfully')
    return redirect('/myApp/task_get/')

def deleteTask(request,id):
    Task.objects.get(id=id).delete()
    messages.success(request, 'Task deleted successfully')
    return redirect('/myApp/task_get/')

def addScore_get(request):
    return

def addScore_post(request):
    date = request.POST["date"]
    task = request.POST["task"]
    username = request.POST["username"]
    score = request.POST["score"]

    # s = Score()
    # s.date = date
    # s.task_id= task
    # s.username_id = username
    # t.option1 = option1
    # t.option2 = option2
    # t.option3 = option3
    # t.correctans = correctans
    # t.SUBPORTION_id = subPortion
    # t.save()

    messages.success(request, 'Task added successfully')
    return redirect('/myApp/task_get/')

def editScore_get(request):
    return

def editScore_post(request):
    return

def deleteScore(request):
    return
