// LOAD DATA
let events = JSON.parse(localStorage.getItem("events")) || []

let editIndex = null

// SAVE
function saveToStorage(){
    localStorage.setItem("events", JSON.stringify(events))
}

// MODAL
function openModal(){
    document.getElementById("eventForm").style.display = "block"
    document.body.classList.add("modal-open")
}

function closeModal(){
    document.getElementById("eventForm").style.display = "none"
    document.body.classList.remove("modal-open")
}

// DISPLAY EVENTS
function displayEvents(){

    let container = document.getElementById("eventList")
    container.innerHTML = ""

    events.forEach((event, index) => {

        container.innerHTML += `
        <div class="card">
            <div class="card-body">

                <div class="card-title">${event.title || ''}</div>
                <div class="card-desc">${event.desc || ''}</div>

                <p><strong>Date:</strong> ${event.date || ''}</p>
                <p><strong>Time:</strong> ${event.startTime || ''} - ${event.endTime || ''}</p>
                <p><strong>Capacity:</strong> ${event.capacity}</p>

                <button class="edit" onclick="editEvent(${index})">Edit</button>
                <button class="delete" onclick="deleteEvent(${index})">Delete</button>

            </div>
        </div>
        `
    })
}

// OPEN ADD FORM
function openAddForm(){

    editIndex = null
    document.getElementById("formTitle").innerText = "Add Event"

    document.getElementById("eventTitle").value = ""
    document.getElementById("eventDate").value = ""
    document.getElementById("startTime").value = ""
    document.getElementById("endTime").value = ""
    document.getElementById("capacity").value = ""
    document.getElementById("eventDesc").value = ""

    openModal()
}

// EDIT EVENT
function editEvent(index){

    editIndex = index
    let event = events[index]

    document.getElementById("formTitle").innerText = "Edit Event"

    document.getElementById("eventTitle").value = event.title || ""
    document.getElementById("eventDate").value = event.date || ""
    document.getElementById("startTime").value = event.startTime || ""
    document.getElementById("endTime").value = event.endTime || ""
    document.getElementById("capacity").value = event.capacity || ""
    document.getElementById("eventDesc").value = event.desc || ""

    openModal()
}

// SAVE EVENT
function saveEvent(){

    let title = document.getElementById("eventTitle").value
    let date = document.getElementById("eventDate").value
    let startTime = document.getElementById("startTime").value
    let endTime = document.getElementById("endTime").value
    let capacity = document.getElementById("capacity").value
    let desc = document.getElementById("eventDesc").value

    if(!title || !date || !startTime || !endTime || !capacity){
        alert("Please fill in all required fields")
        return
    }

    if(editIndex === null){

        events.push({
            title,
            date,
            startTime,
            endTime,
            capacity: parseInt(capacity),
            desc
        })

    } else {

        events[editIndex] = {
            ...events[editIndex],
            title,
            date,
            startTime,
            endTime,
            capacity: parseInt(capacity),
            desc
        }

    }

    saveToStorage()
    displayEvents()
    closeModal()
}

// DELETE EVENT
function deleteEvent(index){
    events.splice(index, 1)
    saveToStorage()
    displayEvents()
}

// CANCEL
function cancelEvent(){
    closeModal()
}

// EXTRA
function browseEvents(){
    displayEvents()
}

function viewMyEvents(){
    alert("Showing your events")
}

// INITIAL LOAD
displayEvents()