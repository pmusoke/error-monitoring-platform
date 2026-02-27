# Philip Musoke's Error Tracker


## Project Description
This application is an error tracking app for projects which were built with the usage of Python. Essentially, if a user has built a project with the use of python and then has subsequently deployed it out to the world, in a scenorio where a runtime error has occured while the users customers are using the application, this error will be tracked and logged onto Philip Musoke's Error Tracker, where the user will then be able to view the details of error which occured when the customer used the application and from there, have the information neeeded to resolve the runtime error which occured. The main inspiration behind this project was Sentry.io 



## File Contents

### Created Files
The created files include:

#### tracker folder, which was created via Django, contains: 
- __init__.py ; asgi.py ; seetings.py ; urls.py; wsgi.py 
- manage.py, which was created when the Django application was ran. manage.py is also the file which is needed, going forward to run the application
- in relation to the urls.py, the edit made here was to include all the the relevant/related url pathways which are found in the logger directory
- The folders within tracker includes tracker, logger, and folder


##### logger folder
The logger folder, which was created via "python manage.py startapp logger" with the purpose of creating a logger application. The logger folder contains __init__.py, admin.py, apps.py, models.py, tests.py, urls.py, views.py

- admin.py, the edits made here, this is for the purpose of being able to be a site adminstrator, from which I would be able to view, edit and delete the different models relating to the logger application
- models.py contains the models relating to the logger application, such as the User; Project; Error and Error Line. These are the four models within the logger application 
- urls.py contains all of the relevant pathways and urls that relevant users are able access when they are on the tracker website. 
- views.py contains the python coding, ie the lines of code which deals with the backend of the website, the logic of the website. This includes the verifition of credentials prior to logging a user into the website; allowing users to register with the website; the creation of new projects; creation of the helper files; providing the helper file to allow users to download the helper file; receiving an error when an error has occured and adding this error to the database; gathering all information relating to an error from the database ; as well as the logic which deals with wheather or not an error has been read or unread, or resolved or unresolved. 

Within the pathway of static/logger, the two files here are error.js and style.css:
- error.js contains lines of code which deals with the front end of the website, mainly, displaying an error in detail. This file also contains coding which deals with allowing users to mark an error as resolved or as unresolved in real time as well as marking an errror as read or unread in real time, ie without having to refresh the website. 
- styles.css contains lines of code which relates to the styling and display of how the website looks. 

Within the pathway of templates/logger, this contains all of the html files:
- errors_list.html is a dynamic html page, which for a user, will display a list of erros in its summarised form, showing for each error, the project name, the error type, the occurances and its status. The dynamism comes in as this view can be for all errors, unresolved errors or resolved errors. 
- index.html is the home page for users, which tells users what the website is about. 
- layout.html contains the html elements that I want to be visible in all pathways, no matter where the user is 
- loggingout.html contains the log out page, where users are able to log out of the website. 
- login.html contains the log in page, where users are able to log into the website 
- newproject.html contains the page where a new project and a new helper file is generated for the user, as well as the instructions on how the user should set up there code once they have downloaded the helper file. In this view is also where a helper file can be downloaded. 
- register.html contains the page where new users who dont have a project can register a profile on the website. 
- viewprojects.html contains the page which shows the summary of all the projects created by the user, such as the project name; the project creator ; the project platform and the creation date 

##### folder folder
This folder folder/filetemplate path contains the starterfile.txt.

- starterfile.txt is the helper file in a txt format. This file serves as the template which eventually becomes the helper file that will be donwloaded by the user as a helper.py file. What happens is when a new project is triggered, there is a function in views.py which will open obtain the contents from the starterfile.txt and using infomration from this, along with information relating to the user and the project from the models, create a helper.py file , the file which will be downloaded by the user and once the user has set up the project and an error has occured, the helper.py file, which is triggered as a result of the error, will communicate error information to the django application. Thus, starterfile.txt serves as a template to generate the helper.py for each specific project

The pathway, folder/users contains the helper.py file
- helper.py is the python file that the user will download and when the file is downloaded by the user and the user has set up the project and an error has occured, the helper.py file, which is triggered as a result of the error, will communicate error information to the django application. Thus, the helper.py file is responsible for communicating errors which occured in the users project to the django application. This contains the lines of code which listens out for a runtime error, exctracts the information relating to the runtime error and sending this information over to the Django application




## How to run the application 
To run this application, two seperate terminals will be needed, one to ensure that the Django application is indeed running, and the other to do the neccesary functions within a terminal, such as making directories or python files and running the python files. 

In one of the terminals, you will run "python3 manage.py runserver" to get the application up and running. 

Once in the website, you will be required to log in. If you do not have a profile with the website, you will have to register first and then from there, you can log into the website. 

To create a new project, on the left navigation panel, you can click on Create New Project 

The website should then display "How to use" instructions, as well as a form to create a project. This will require a project name and the platform choice (which in this case will be Python). You can enter your projectname and python and click on the "Create Project" button. When Create Project is clicked, there should be a "Download Helper File" link in yellow and in bold, which will allow you to download the helper file. Download this helper file

Once the helper.py file has been downloaded, in the second terminal, you can create a directory for your project, where you python project will be stored. This folder should also contain helper.py. You can then create the python file in which you will be doing work on. At the top of the file, the first thing to do is, to say on line 1: "import helper". 

To test that you are up and running, run this line of code in your python file: "zero_division = 1 / 0 ".

After running that code and getting a runtime error, you can then go back to the website, and click on "View Projects" on the left navigation pannel. On the screen, click on "All Errors" or "Unresolved Errors" and the ZeroDivisionError should be visible. You can click anywhere on this error to view the error in detail. When this is done, what should be visible as the full detail of the error, which should look similar to the error view which is shown in the terminal view. 

If the error has been resolved offline, you can click on the "Resolved" button. If you are done with viewing the error, you can return to the previous view by clicking on the "Return" button. 
