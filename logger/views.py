from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect

from django.http import JsonResponse

from django.http import FileResponse

from django import forms

from django.db import IntegrityError

from django.contrib.auth import authenticate, login, logout

from django.urls import reverse

from django.contrib.auth.decorators import login_required

from .models import User, Project, Error, Error_Line

import json

import os

# Create your views here.
PLATFORMS = {
    "Python": "Python"
}

#orignial path


class TestForm(forms.Form):
    my_test = forms.CharField(label="my test")

class RegistrationForm(forms.Form):
    username = forms.CharField(label="username", widget=forms.TextInput(attrs={"class": "regformone"}))
    email = forms.CharField(label="email", widget=forms.TextInput(attrs={"class": "regformone"}))
    password = forms.CharField(label="password", widget=forms.PasswordInput(attrs={"class": "regformone"}))
    confirm = forms.CharField(label="confirm password", widget=forms.PasswordInput(attrs={"class": "regformone"}))


class LoginForm(forms.Form):
    username = forms.CharField(label="username", widget=forms.TextInput(attrs={"class": "loginform"}))
    password = forms.CharField(label="password", widget=forms.PasswordInput(attrs={"class": "loginform"}))


class ProjectForm(forms.Form):
    projectname = forms.CharField(label="projectname", widget=forms.TextInput(attrs={"class": "project-form"}))
    platform = forms.CharField(label="platform", widget=forms.Select(choices=PLATFORMS, attrs={"class": "project-form"}))


def index(request):

    if request.method == "POST":
        data = json.loads(request.body)

        form = TestForm(request.POST)

        if form.is_valid():


            return render(request, "logger/index.html", 
                {"form": TestForm()})



    else:
        form = TestForm()

        try:
            error = Error.objects.all()
        except:
            print(f"move on")
            
        
    return render(request, "logger/index.html", {
        "active_page": "index"
    })




def register(request):
    if request.method == "POST":
        
        form = RegistrationForm(request.POST)

        if form.is_valid():
            username = request.POST["username"]
            email = request.POST["email"]
            password = request.POST["password"]
            confirm = request.POST["confirm"]

            if password != confirm:
                return render(request, "logger/register.html", {
                    "message": "passwords do not match",
                    "form": RegistrationForm()
                })
            
            
            try:
                user = User.objects.create_user(username, email, password)
                user.save()
            except IntegrityError:
                return render(request, "logger/register.html", {
                    "message": "username is already in use",
                })
            
            login(request, user)

            return HttpResponseRedirect(reverse("index"))
        
    else:
        form = RegistrationForm()

        return render(request, "logger/register.html", {
            "form": form,
            "active_page": "registration"
        })
    

def login_view(request):
    if request.method == "POST":

        form = LoginForm(request.POST)

        if form.is_valid():
            username = request.POST["username"]
            password = request.POST["password"]
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return HttpResponseRedirect(reverse("index"))
            
            else:
                return render(request, "logger/login.html", {
                    "message": "Username and/or Password are not valid", 
                    "form": form
                })
            

    else:
        form = LoginForm()

        return render(request, "logger/login.html", {
            "form": form
        })


@login_required
def newproject(request):

    if request.method == "POST":

        form = ProjectForm(request.POST)

        if form.is_valid():
            projectname = request.POST["projectname"]

            user = request.user 

            maker = User.objects.get(username=user)
            nplatform = request.POST["platform"]

            project = Project.objects.create(
                name = projectname,
                creator = maker, 
                platform = nplatform
            )
            project.save()

            filegenerator(project.creator.username, project.pk)


            original_path = os.getcwd()

            print(f"original path is {original_path}") 

            unadjustedpathe = original_path + f"/folder/users/{project.creator.username}/{project.pk}/helper.py"



            unadjustedpath = f"/Users/Faith/web50/pmusoke/web50/projects/2020/x/capstone/tracker/folder/users/{project.creator.username}/{project.pk}/helper.py"

            path = unadjustedpathe.replace("/", "+")

            os.chdir(original_path)



            return render(request, "logger/newproject.html", {
                "form": form, 
                "message": "Project successfuly created. Please find the download link below",
                "link": path
            })
        

    else:
        form = ProjectForm()
        return render(request, "logger/newproject.html", {
            "form": form
        })

@login_required
def download(request, link):

    string_link = str(link)

    nlink = string_link.replace("+", "/")

    print(f"nlink is {nlink}")

    # response = FileResponse(open("/Users/Faith/VS_code/webdev/finalproject/tracker/folder/users/john/3/helper.py", "rb"), as_attachment=True)

    # return response

    response = FileResponse(open(nlink, "rb"), as_attachment=True)

    return response




@login_required
def loggingout(request):
    return render(request, "logger/loggingout.html", {
        "active_page": "logging out"
    })


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))

        
        

def trigger(request):

    if request.method == "POST":
        data = json.loads(request.body)

        project_id = data["project_id"]

        project = Project.objects.get(pk=project_id)

        uncleanerrotype = data["error_type"]

        instanceone = uncleanerrotype.index("'")
        instancetwo = uncleanerrotype.rindex("'")

        cleanerrortype = uncleanerrotype[(instanceone+1):(instancetwo)]

        message = data["msg"]

        length = len(message)


        error = Error.objects.create(
            related_project = project, 
            error_type = cleanerrortype, 
            error_value = data["error_value"],
            error_traceback = data["error_traceback"],
            file_name = data["file_name"],
            line_number = data["line_number"],
            name = data["name"],
            line = data["line"],
        )
        error.save()

        submsg = []
        for m in range(len(message)):
            submsg.append([m, message[m]])

            error_line = Error_Line.objects.create(
                related_error = error,
                individual_line = message[m]
            )
            error_line.save()

        



        return index(request)
    
    else:
        return index(request)
    
@login_required
def viewprojects(request, user):
    vuser = user

    currentuser = User.objects.get(username=vuser)

    try:
        projects = Project.objects.all().filter(creator=currentuser)
    except:
        return render(request, "logger/viewprojects.html", {
            "message": "No projects have been created yet. Click on the below to create a new project", 
            "active_page": "view_projects"
        })

    return render(request, "logger/viewprojects.html", {
        "projects": projects, 
        "active_page": "view_projects"
    })


@login_required
def all_errors(request, user):

    cuser = User.objects.get(username=user)


    try:
        errors = Error.objects.all().filter(related_project__creator=cuser)
    except:
        return render(request, "logger/errors_list.html", {
            "message": "No outstanding errors noted. Screen will start to populate as errors occur in your code",
            "active_page": "view_projects"
        })
    
    return render(request, "logger/errors_list.html", {
        "errors": errors.order_by("-timing"),
        "active_page": "view_projects"
    })


@login_required
def unresolved_errors(request, user):

    cuser = User.objects.get(username=user)
    
    try:
        errors = Error.objects.all().filter(related_project__creator=cuser, addressed=False)
    except:
        return render(request, "logger/errors_list.html", {
            "message": "No outstanding errors noted. Screen will start to populate as errors occur in your code",
            "active_page": "view_projects"
        })
    
    return render(request, "logger/errors_list.html", {
        "errors": errors.order_by("-timing"),
        "active_page": "view_projects"
    })


@login_required
def resolved_errors(request, user):

    cuser = User.objects.get(username=user)
    
    try:
        errors = Error.objects.all().filter(related_project__creator=cuser, addressed=True)
    except:
        return render(request, "logger/errors_list.html", {
            "message": "No outstanding errors noted. Screen will start to populate as errors occur in your code",
            "active_page": "view_projects"
        })
    
    return render(request, "logger/errors_list.html", {
        "errors": errors.order_by("-timing"),
        "active_page": "view_projects"
    })



def detail(request, error_id):
    
    error = Error.objects.get( related_project__creator__username = request.user ,pk=error_id)




    return JsonResponse(error.serialise())




def detail_line(request, error_id):

    error = Error.objects.get( related_project__creator__username = request.user, pk=error_id)

    error_lines = Error_Line.objects.all().filter(related_error = error_id)

    return JsonResponse([error_line.serialise() for error_line in error_lines], safe=False)





def update_viewed(request, error_id):

    if request.method == "PUT":

        data = json.loads(request.body)

        error = Error.objects.get(related_project__creator__username = request.user ,pk=error_id)

        if error.viewed == True:
            return HttpResponse(status=204)
        else:
            error.viewed = data["viewed"]
            error.save()
            return HttpResponse(status=204)
        

def update_status(request, error_id):

    if request.method == "PUT":

        data = json.loads(request.body)

        error = Error.objects.get(related_project__creator__username = request.user ,pk=error_id)

        error.addressed = data["status"]
        error.save()

        return HttpResponse(status=204)
    

def update_read(request, error_id):

    if request.method == "PUT":

        data = json.loads(request.body)

        error = Error.objects.get(related_project__creator__username = request.user ,pk=error_id)

        error.viewed = data["status"]
        error.save()

        return HttpResponse(status=204)
    

def filegenerator(name, code):

    original_path = os.getcwd()

    username = name
    projectcode = str(code)

    startingpath = os.getcwd()

    dirone = startingpath + f"/folder/users/{username}"
    dirtwo = startingpath + f"/folder/users/{username}/{projectcode}"

    standardpath = startingpath + f"/folder/users"

    txtpath = startingpath + f"/folder/filetemplate/starterfile.txt"

    try:
        os.chdir(dirone)

        try:
            os.chdir(dirtwo)

        except:
            os.mkdir(dirtwo)
            os.chdir(dirtwo)

            helpercreator(name, code, txtpath)

            os.chdir(original_path)


            
    except:
        os.chdir(standardpath)
        os.mkdir(username)
        
        os.chdir(dirone)
        os.mkdir(dirtwo)
        os.chdir(dirtwo)


        helpercreator(name, code, txtpath)

        os.chdir(original_path)



def helpercreator(name, code, filepath):

    username = name
    projectcode = str(code)

    with open(filepath) as f:
        nf = open("helper.py", "x")
        for x in f:
            if str(x).rstrip().lstrip() == '"username": "username_value",':
                ntext = x.replace("username_value", username)
                nf.write(ntext)
            elif str(x).lstrip().rstrip() == '"project_id": "projectid_value",':
                ntext = x.replace("projectid_value", projectcode)
                nf.write(ntext)
            else:
                nf.write(x)

