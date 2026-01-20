from django.shortcuts import render, redirect

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import check_password

from django.contrib.auth import update_session_auth_hash

from jobAppp.models import*



def homePage(req):

    return render(req, "homePage.html")


def Login(req):
    if req.method=="POST":
        UserName=req.POST.get("UserName")
        Password=req.POST.get("Password")

        user=authenticate(req, username=UserName, password=Password)

        if user:
            login(req, user)
            messages.success(req, "Login Success")
            return redirect("Joblist")

    return render(req, "login.html")


def Register(req):
    if req.method=="POST":
        FullName=req.POST.get("FullName")
        UserName=req.POST.get("UserName")
        Email=req.POST.get("Email")
        Password=req.POST.get("Password")
        ConfirmPassword=req.POST.get("ConfirmPassword")
        UserType=req.POST.get("UserType")

        user_exist=customUser.objects.filter(username=UserName).exists()

        if user_exist:
            messages.warning(req, "Username Already Exist")
            return redirect("register")
        

        if Password==ConfirmPassword:
            customUser.objects.create_user(
                full_name=FullName,
                username=UserName,
                email=Email,
                password=Password,
                user_type=UserType
            )
            messages.success(req, "Account Created Successfully")
            return redirect("login")
        else:
            messages.warning(req, "Password Dose not match")

            return redirect("register")


    return render(req, "register.html")

@login_required
def UserProfile(req):


    return render(req, "UserProfile.html")


def LogOut(req):
    logout(req)
    messages.success(req, "Logout Successfully")
    return redirect("login")



def ChangePassword(req):
    current_user=req.user

    CurrentPassword=req.POST.get("CurrentPassword")
    NewPassword=req.POST.get("NewPassword")
    ConfirmPassword=req.POST.get("ConfirmPassword")

    if check_password(CurrentPassword, current_user.password):

        if NewPassword==ConfirmPassword:
            current_user.set_password(NewPassword)
            current_user.save()
            update_session_auth_hash(req, current_user)

            messages.success(req, "Password Change Successfully")

            return redirect("UserProfile")

    return render(req, "ChangePassword.html")




@login_required
def JobAdd(req):



    if req.method=="POST":
        JobTitle=req.POST.get("JobTitle")
        JobDescription=req.POST.get("JobDescription")
        JobCategory=req.POST.get("JobCategory")
        SkillRequeired=req.POST.get("SkillRequeired")
        CompanyName=req.POST.get("CompanyName")
        JobLocation=req.POST.get("JobLocation")
        Salary=req.POST.get("Salary")
        

        jobModel.objects.create(
            job_title=JobTitle,
            job_description=JobDescription,
            job_category=JobCategory,
            job_skills_required=SkillRequeired,
            company=CompanyName,
            job_location=JobLocation,
            salary=Salary,
            user_type=req.user
        )
        messages.success(req, "Job Created Successfully")
        return redirect("Joblist")


    return render(req, "JobAdd.html")

@login_required
def Joblist(req):
    job_data=jobModel.objects.filter(user_type=req.user)

    # all_job_data=jobModel.objects.all()

    full_time=jobModel.objects.filter(job_category='Full_Time')
    part_time=jobModel.objects.filter(job_category='Part_Time')
    remote_data=jobModel.objects.filter(job_category='Remote')
    internship_data=jobModel.objects.filter(job_category='Internship')

    job_type=req.GET.get("job_type")

    if job_type:
        job_type_data=jobModel.objects.filter(job_category = job_type)

    else:
        job_type_data=jobModel.objects.all()



    context={
        'job_data':job_data,
        # 'all_job_data':all_job_data,
        'full_time':full_time,
        'part_time':part_time,
        'remote_data':remote_data,
        'internship_data':internship_data,
        'job_type_data':job_type_data

    }

    return render(req, "Joblist.html", context)



def JobApply(req):

    return render(req, "JobApply.html")

@login_required
def SubjectList(req):
    csc_data=SubjectModel.objects.filter(dept_type='Csc')
    eee_data=SubjectModel.objects.filter(dept_type='eee')
    civil_data=SubjectModel.objects.filter(dept_type='civil')


    deptmnt=req.GET.get("dept_type")

    if deptmnt:
        deptData=SubjectModel.objects.filter(dept_type = deptmnt)

    else:
        deptData=SubjectModel.objects.all()


    context={
        'Csc_data':csc_data,
        'Eee_data':eee_data,
        'Civil':civil_data,
        'dep_data':deptData,
        'select_deprtmnt':deptmnt
    }

    return render(req, "DepertmentList.html", context)