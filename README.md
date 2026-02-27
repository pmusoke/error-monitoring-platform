# Philip Musoke's Error Tracker


## Project Description
This application is an error tracking app for projects which were built with the usage of Python. Essentially, if a user has built a project with the use of python and then has subsequently deployed it out to the world, in a scenorio where a runtime error has occured while the users customers are using the application, this error will be tracked and logged onto Philip Musoke's Error Tracker, where the user will then be able to view the details of error which occured when the customer used the application and from there, have the information neeeded to resolve the runtime error which occured. The main inspiration behind this project was Sentry.io 

## Distinctness and Complexity 
The previous problem sets done in this course included: 

- The Google HTML problem set 
- The Encyclopedia problem set 
- The eBay problem set 
- The Mail problem set 
- The Social Network problem set 


### Philip Musoke's Error Tracker vs Encyclopedia 
#### Conceptually:
Philip Musoke's Error Tracker is an error tracking website, while the Encyclepia project was an Encyclopedia project, which stored and displayed infomration

#### Functionallities:
In the case of the Encyclopedia, in order to create a new page/new entry, this had to be done manually on the webpage. Philip Musoke's Error Tracker was distinct from the encyclopedia due to the fact that for a new error to be tracked, it is a python file that makes the entry, not the user. This involved complexity, as I needed to code the helper python file which captured the information needed to make a new "error" in the untitled project, whereas with the encyclopedia, an entry is done manually by a user on the website itself. 

In addition, the Encyclopedia had the python-markdown2 package, which converted markdown documentation into HTML. Philip Musoke's Error Tracker was distinct and more complicated than this, as the Error Tracker was obtaining information from the same source as the error lines which are printed out in the terminal view, in its raw format, and from its raw format, it first had to be split up in order to be added to the django model, of which from there, conversion to make the text which is seen on the HTML was done in JavaScript, which involved dealing with the different charecters ; empty spaces ; sub-paragraphs ; making text bold or a distinct/different colour based on if certain criteria had been met or not. 

In addition, the Encyclopedia, when editing a page, the edit page was made directly making use of HTML and python. The Error Tracker was distinct and more complicated than this, because in the Error Tracker, the editing done in this perspective is editing if an error has been read or not as well as if it has been resolved or not, with a unread error having a black backround while the read error has a grey background and for editing if the error was resolved or not, unresolved errors had red text while resolved errors had green text. All this to say, the detail page in the Error Tracker (where those 2 details of the error can be edited), was designed in Javascript and not in HTML or python. Designing this page in Javascript is more complicated than doing it in HTML/Python. In addition, the edits made, are effective immediately in the Error Tracker (ie effective without having to reload the page) whereas in the Encyclopedia, saving and refreshing did have to take place. 

Thus, the Error Tracker was more distinct and complicated due to having to handle and convert raw data; a new entry is done in the background and not manually by a user on the website itself and designing a page with the use of Javascript soley. 


### Untitled Philip Musoke's Error Tracker vs Commerce
#### Conceptually:
The untitled project is an error tracker while the Auction website is a commerce auction site

#### Functionalities:
In the case of the Commerce, in order to create a new page/new listing, this had to be done manually on the webpage. The Error Tracker was distinct from the commerce website due to the fact that for a new error to be tracked, it is a python file that makes the entry, not the user. This involved complexity, as I needed to code the helper python file which captured the information needed to make a new "error" in the Error Tracker, whereas with the commerce website, a new listing is done manually by a user on the website itself. 


In the case of the Listing page, this page was designed making use of HTML and Python. The Error Tracker was distinct from the commerce website due to the fact that the detail for an error page was done and rendered using only Javascript, which was more complicated than rendring it via python and designing it in HTML directly done in Commerce. 

In addition, the process to create a new listing was not as complicated as the process to create a new error on the Error Tracker, as the new listing was a manual entry on the website, while the Error Tracker, first a helper file has to be downloaded by the user, and imported in their python file. Creating this helper python file included factoring in the username and project id. 

Thus, Error Tracker was more complicated and distinct than the commerce problem set due to creating the python file which logs an error in place of a user doing it manually on the website; the use of Javascript to render a page, which the commerce website did not included and logging a new error was a more complicated process than making a new listing in the Commerce problem set 


### Philip Musoke's Error Tracker vs Mail
#### Conceptually:
Philip Musoke's Error Tracker is an error tracker while the Mail problem set dealt with emails 

#### Functionalities:
By default, the Error Tracker was more complicated than the mail problem set due to the fact that the Error Tracker included the python, html, css files and javascript files needing to be coded whereas in the mail problem set, it was only the javascript which had to be coded. 


### Philip Musoke's Error Tracker vs Network
#### Conceptually:
Philip Musoke's Error Tracker is an error tracker while the Netork app was a social media website

#### Functionalities:
In the case of Network, in order to create a new post, this had to be done manually on the webpage. The Error Tracker was distinct from the social media website due to the fact that for a new error to be tracked, it is a python file that makes the entry, not the user. This involved complexity, as I needed to code the helper python file which captured the information needed to make a new "error" in the Error Tracker project, whereas with the social media website, a new post is made manually by a user on the website itself. 


An added complexity was the display for editing an error in the Error Tracker (ie editing if the error was resolved or not as well as if it was read or not). In the case of the social media problem set, when using the API to fetch the data from the server, the post was already in a presentable format, while this was not the case for the Error Tracker project. With the Error Tracker, after fetching the data from the server using the API, the data is in its raw formatt, ie identicale to how it is seen in the terminal, and thus, using the Javascript, there was the complexity of dealing with the different charecters ; empty spaces ; sub-paragraphs ; making text bold or a distinct/different colour based on if certain criteria had been met or not. 

Philip Musoke's Error Tracker was thus more complicated due to an error being logged being done by a python file and not manually like how a post is made on the social media website, as well as having to handle and convert raw data, which didn't have to be done with the social media problem project. 


### Additional notes on complexities 
The Error Tracker was more complicated than the projects sets throughout the course, as I had to read up on the sys and traceback libraries and their documentation to learn about how to deal with python errors, without the use of the try/except function. These libraries allowed for me to break down the details about the error in such a way that the error could be added into the relevant models. 

An additional complexity in executing Philip Musoke's Error Tracker was being able to make a post from a python file, which was not a part of the Django application to the Django application, as a post could not be made to the Error Tracker(Django Application) without the CSRF token. To work around this, I had to make use of requests library within the external python file, in that external python file, send a get request to the Django app(Error Tracker) and with the response from that request, getting the cookie, which contained the CSRF token needed to be able to make posts to the Error Tracker (Django application). 

An additional complexity, which the previous projects did not require was making use of File response, which allows for the user to download the helper.py file. When communicating the file paths thats to be dowloaded by the user, between Python and HTML, I had to replace the "/" and "+" in the file path names as this resulted in path name being read as a url, which would cause an error in the application. 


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
