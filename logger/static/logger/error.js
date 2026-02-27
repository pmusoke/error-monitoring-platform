document.addEventListener("DOMContentLoaded", function () {

    document.addEventListener('click', event => {

        const element = event.target 

        if (element.parentElement.className === 'viewed-is-False' || element.parentElement.className === 'viewed-is-True') {

            error_ = element.parentElement.id

            error_id = Number(error_.slice(9))

            let token = document.querySelector('#token').innerHTML

            let utoken = token.replaceAll("'", "")

            fetch(`/${error_id}/update_viewed`, {
                method: "PUT", 
                headers: {
                    "Content-Type": "application/json", 
                    "X-CSRFToken": utoken 
                },
                body: JSON.stringify({
                    viewed: true
                })
            })

            element.parentElement.className = "viewed-is-True"

            fetch(`/${error_id}/detail`)
                .then(response => response.json())
                .then(derror => {
                

                    document.querySelector("#project_block").style.display = "none";

                    let edetaildiv = document.createElement('div')
                    edetaildiv.id = "detailed_view"
                    edetaildiv.className = "project-block"

                    let edetailtable = document.createElement('table')
                    edetailtable.className = "project-table"

                    let rowone = document.createElement('tr')
                    let rowtwo = document.createElement('tr')

                    
                    let markstatus = ""
                    let astatus = ""
                    
                    if (derror["addressed"] === false) {
                        astatus = "text-False"
                        markstatus = "Resolved"
                    } else if (derror["addressed"] === true) {
                        astatus = "text-True"
                        markstatus = "Unresolved"
                    }

                    let vstatus = ""
                    if (derror["viewed"] === false) {
                        vstatus = "viewed-is-False"
                    } else {
                        vstatus = "viewed-is-True"
                    }

                    rowtwo.className = vstatus
                    rowtwo.id = error_id

                    let thone = document.createElement('th')
                    let thtwo = document.createElement('th')
                    let ththree = document.createElement('th')
                    let thfour = document.createElement('th')

                    let tdone = document.createElement("td")
                    tdone.className = astatus
                    let tdtwo = document.createElement("td")
                    tdtwo.className = astatus
                    let tdthree = document.createElement("td")
                    tdthree.className = astatus
                    let tdfour = document.createElement("td")
                    tdfour.className = astatus





                    thone.innerHTML = "Project Name"
                    thtwo.innerHTML = "Error Type"
                    ththree.innerHTML = "Occurance"
                    thfour.innerHTML = "Status"

                    tdone.innerHTML = derror["project_name"]
                    tdtwo.innerHTML = derror["type"]
                    tdthree.innerHTML = derror["timing"]
                    

                    if (derror['addressed'] === false) {
                        tdfour.innerHTML = "Unresolved"
                    }
                    else if (derror['addressed'] === true) {
                        tdfour.innerHTML = "Resolved"
                    }

                    rowone.append(thone);
                    rowone.append(thtwo);
                    rowone.append(ththree);
                    rowone.append(thfour);

                    rowtwo.append(tdone);
                    rowtwo.append(tdtwo);
                    rowtwo.append(tdthree);
                    rowtwo.append(tdfour);

                    edetailtable.append(rowone);
                    edetailtable.append(rowtwo);

                    edetailtable.className = "project-table"

                    edetaildiv.append(edetailtable);


                    fetch(`/${error_id}/detail_line`)
                        .then(response => response.json())
                        .then(lines => {

                            let termview = document.createElement("h3")
                            termview.innerHTML = "Terminal View"
                            termview.className = "head-three"

                            edetaildiv.append(termview)
                            
                            

                            for (let i = 0; i < lines.length; i++) {

                                let mainpara = document.createElement("p")
                                let subpara = document.createElement("p")

                                let draftline = lines[i]["individual_line"]

                                let firstedit = draftline.replace("<", "&lt")
                                let line = firstedit.replace(">", "&gt")

                                index = line.search("\n")

                                let subline = draftline.slice(index)



                                if (subline.trim() === "") {

                                    if (i === (lines.length - 1)) {
                                        let lastlinearray = line.split(":")
                                        let lastline = ""

                                        for (let l = 0; l < lastlinearray.length; l++) {
                                            if (lastlinearray[l] === derror["type"]) {
                                                let temptext = lastline 
                                                let newlastline = temptext  + `<span class="purple-text-bold">${lastlinearray[l]}</span>` + ":"

                                                lastline = newlastline

                                            }

                                            else {
                                                let temptext = lastline
                                                let newlastline = temptext + `<span class="purple-text">${lastlinearray[l]}</span>`

                                                lastline = newlastline
                                            }
                                        }

                                        mainpara.innerHTML = lastline
                                        edetaildiv.append(mainpara)


                                    } else if ((line.indexOf("Error:") > -1) || (line.indexOf("error:") > -1) ) {

                                        let colonindex = line.indexOf(":")

                                        let halfone = line.slice(0, colonindex)
                                        let halftwo = line.slice((colonindex + 1))

                                        mainpara.innerHTML = `<span class="purple-text-bold">${halfone}</span>` + ":" + " " + `<span class="purple-text">${halftwo}</span>` 
                                        edetaildiv.append(mainpara)
                                    }
                                    
                                    
                                    
                                    
                                    else {
                                        mainpara.innerHTML = line
                                        edetaildiv.append(mainpara)
                                    }




                                } else {

                                    let mainline = line.slice(0, index)

                                    let commaindex = mainline.search(",")

                                    if (commaindex === -1) {
                                        mainpara.innerHTML = mainline
                                        subpara.innerHTML = subline.replaceAll("~", "").replaceAll("^", "")

                                        edetaildiv.append(mainpara)
                                        edetaildiv.append(subpara)

                                    } else if (commaindex > -1) {
                                        mainlinearray = mainline.split(" ") 

                                        let mainlinestring = ""
                                        let spacesneeded = 0
                                        
                                        

                                        for (let i = 0; i < mainlinearray.length; i++) {

                                            if (mainlinearray[i] === '') {
                                                spacesneeded++
                                            }

                                            else if (mainlinearray[i].replaceAll('"', '').replace(',','') === derror["file_name"]) {
                                                let temptext = mainlinestring
                                                let newmainlinestring = temptext + " " + `<span class="purple-text">${mainlinearray[i].replace(',','')}</span>` + ","
                                                
                                                mainlinestring = newmainlinestring
                                            }

                                            else if ( Number.isInteger(Number(mainlinearray[i].replace(",", ""))) ) {
                                                let temptext = mainlinestring
                                                let newmainlinestring = temptext + " " + `<span class="purple-text">${mainlinearray[i].replace(",", "")}</span>` + "," 

                                                mainlinestring = newmainlinestring
                                            }
                                                
                                            else if (i === 3) {
                                                let temptext = mainlinestring
                                                let newmainlinestring = temptext + " " + `<span class="purple-text">${mainlinearray[i].replace(',','')}</span>` + "," + " "

                                                mainlinestring = newmainlinestring
                                            }
                                                

                                            else if (i === (mainlinearray.length - 1)) {
                                                let temptext = mainlinestring
                                                let newmainlinestring = temptext + " " + `<span class="purple-text">${mainlinearray[i]}</span>`

                                                mainlinestring = newmainlinestring
                                            }

                                            else {
                                                let temptext = mainlinestring
                                                let newmainlinestring = temptext + " " + mainlinearray[i]

                                                

                                                mainlinestring = newmainlinestring
                                            }
                                        }


                                        mainpara.innerHTML = mainlinestring
                                        mainpara.style.marginBottom = "0rem"
                                        let left_rem = Math.round((spacesneeded * 0.8))
                                        mainpara.style.marginLeft = `${left_rem}rem`
                                        let subneeded = subparagraphs(subline.replaceAll("~", "").replaceAll("^", ""))




                                        subpara.innerHTML = subline.replaceAll("~", "").replaceAll("^", "")

                                        edetaildiv.append(mainpara)
                                        // edetaildiv.append(subpara)
                                        for (let s = 0; s < subneeded.length; s++) {
                                            let ptag = document.createElement("p")
                                            ptag.innerHTML = subneeded[s]["line"]
                                            ptag.style.marginLeft = `${subneeded[s]["spaces"]}rem`
                                            ptag.style.marginTop = "0rem"
                                            ptag.style.marginBottom = "0rem"

                                            if (subneeded[s]["spaces"] < left_rem) {

                                                let adjrem = left_rem + 1
                                                ptag.style.marginLeft = `${adjrem}rem`


                                            }

                                            else {
                                                console.log("spacing makes sense here")
                                                console.log(`rem for subtext is ${subneeded[s]["spaces"]}`)
                                                console.log(`rem for maintext is ${left_rem}`)
                                            }

                                            edetaildiv.append(ptag)



                                            

                                        }


                                    }

                                    
                                }


                                

                            }

                            let pfive = document.createElement("p")

                            pfive.innerHTML = `Mark error as ${markstatus}: <button class="${markstatus}">${markstatus}</button>`                    
        
                            edetaildiv.append(pfive)
        
                            let psix = document.createElement("p")
        
                            psix.innerHTML = `Return to Errors View: <button class="return">Return</button>`
        
                            edetaildiv.append(psix)

                            document.querySelector("body").append(edetaildiv)

                            document.addEventListener('click', subevent => {

                                const subelement = subevent.target

                                let ustatus = ""
                                let newstatustable = ""
                                if (subelement.className === "Resolved") {

                                    markstatus = "Unresolved"
                                    astatus = "text-True"
                                    ustatus = true
                                    newstatustable = "Resolved"
                                    tdfour.innerHTML = newstatustable
                                    document.querySelector(`#status_${error_id}`).innerHTML = newstatustable

                                    current_url = window.location.href

                                    current_url_array = current_url.split("/")

                                    current_page = current_url_array[current_url_array.length - 1]

                                    

                                    if (current_page === "unresolved_errors") {
                                        document.querySelector(`#error_id_${error_id}`).style.display = "none"
                                        console.log("display, this was encountered")
                                    }

                                } else if (subelement.className === "Unresolved") {
                                    markstatus = "Resolved"
                                    astatus = "text-False"
                                    ustatus = false
                                    newstatustable = "Unresolved"
                                    tdfour.innerHTML = newstatustable
                                    document.querySelector(`#status_${error_id}`).innerHTML = newstatustable

                                    current_url = window.location.href

                                    current_url_array = current_url.split("/")

                                    current_page = current_url_array[current_url_array.length - 1]



                                    if (current_page === "resolved_errors") {
                                        document.querySelector(`#error_id_${error_id}`).style.display = "none";
                                        console.log("display, this was encountered")
                                    }


                                }

                                pfive.innerHTML = `Mark error as ${markstatus}: <button class="${markstatus}">${markstatus}</button>` 

                                tdone.className = astatus
                                tdtwo.className = astatus
                                tdthree.className = astatus
                                tdfour.className = astatus


                                if (subelement.className !== "" && subelement.className === "Resolved" || subelement.className === "Unresolved") {
                                    fetch(`/${error_id}/update_status`, {
                                        method: "PUT", 
                                        headers: {
                                            "Content-Type": "application/json", 
                                            "X-CSRFToken": utoken 
                                        },
                                        body: JSON.stringify({
                                            status: ustatus
                                        })
                                    })
                                } 






                            })

                            document.addEventListener('click', returnevent => {

                                const returnelement = returnevent.target

                                if (returnelement.className === "return") {

                                    let rows = document.querySelector(`#error_id_${error_id}`).children

                                    for (let r = 0; r < rows.length; r++) {
                                        rows[r].className = astatus
                                    }

                                    edetaildiv.style.display = "none"

                                    document.querySelector(`#read-button-${error_id}`).innerHTML = "Mark As Unread"

                            
                                    document.querySelector("#project_block").style.display = "block"

                                }
                            })




                            
                            
                        })     




                    
            })


        }


        if (element.className === "read-button") {


            let eid = Number(element.id.slice(12))

            let tablerow = document.querySelector(`#error_id_${eid}`)

            let cstatus = tablerow.className

            let nstatus = ""
            let nmessage = ""
            let newstatus = ""
            if (cstatus === "viewed-is-True") {
                nstatus = false
                nmessage = "Mark As Read"
                newstatus = "viewed-is-False"
            } else if(cstatus === "viewed-is-False") {
                nstatus = true
                nmessage = "Mark As Unread"
                newstatus = "viewed-is-True"
            }

            let token = document.querySelector('#token').innerHTML

            let utoken = token.replaceAll("'", "")


            if (nstatus !== "") {
                fetch(`/${eid}/update_read`, {
                    method: 'PUT',
                    headers: {
                        "Content-Type": "application/json", 
                        "X-CSRFToken": utoken 
                    },
                    body: JSON.stringify({
                        status: nstatus
                    })
                })

                document.querySelector(`#error_id_${eid}`).className = newstatus
                document.querySelector(`#read-button-${eid}`).innerHTML = nmessage
            }
        }
    })


})


function subparagraphs(text) {

    let textarray = text.split("\n")

    let final_sub = []

    for (let i = 0; i < textarray.length; i++) {

        let spacesneeded = 0
        let line = textarray[i]

        for (let l = 0; l < line.length; l++) {
            if (line[l] === " ") {
                spacesneeded++
            }

            else if (line[l] === '') {
                break
            }

            else {
                break
            }
        }

        if (spacesneeded > 0) {
            let default_rem = 0.8

            let final_rem = Math.round(default_rem * spacesneeded)

            let ptag = document.createElement("p")

            ptag.style.marginLeft = final_rem

            ptag.innerHTML = line

            final_sub.push({
                "line_number": i,
                "line": line,
                "spaces": final_rem
            })

        }

    }



    return final_sub
}
