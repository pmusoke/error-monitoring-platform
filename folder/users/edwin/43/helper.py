import requests
import sys
import traceback

def exceptioneditor(type, value, e):
    msgg = traceback.format_exception(type, value, e)
    etype = type 
    evalue = value
    ee = e

    msg = traceback.extract_tb(value.__traceback__)

    for m in msg:
        m.filename
        m.lineno
        m.name
        m.line

    filename = m.filename
    lineno = m.lineno
    name = m.name
    line = m.line

    ## the actual communication with the django app
    # obtaining the csrf token to be able to post to the django app
    session = requests.Session()
    content = session.get("http://127.0.0.1:8000/trigger")

    dcontent = content.cookies.get_dict()

    # creation of dictionary

    # Received guidance from CS50.ai for this line of code, mainly the formatting, this being the header line
    header = {"Content-Type": "application/json", "X-CSRFToken": dcontent['csrftoken']}
    
    error_noted = {
        "username": "edwin",
        "project_id": "43",
        "error_type": str(etype),
        "error_value": str(evalue),
        "error_traceback": str(ee), 
        "file_name": filename, 
        "line_number": lineno, 
        "name": name, 
        "line": line,
        "msg": msgg
    }

    requests.post("http://127.0.0.1:8000/trigger", headers=header, json=error_noted, cookies = dcontent) 

    sys.excepthook = sys.__excepthook__(type, value, e)



sys.excepthook = exceptioneditor