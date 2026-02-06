from pyscript import display, document

def intrams_checker(e):
    output = document.getElementById("output")
    image = document.getElementById("image")
    output.innerHTML = ""
    image.innerHTML = ""

    fname = document.getElementById("fname").value.strip()
    lname = document.getElementById("lname").value.strip()

    registration = document.querySelector('input[name="registered"]:checked')
    clearance = document.querySelector('input[name="medical"]:checked')

    if not fname or not lname:
        display("Enter full name", target="output")
        return

    if not registration or not clearance:
        display("Answer all questions", target="output")
        return

    if registration.value != "registered":
        display(f"{fname}, you are not registered for Intrams.", target="output")
        return

    if clearance.value != "cleared":
        display(f"{fname}, you are not medically cleared.", target="output")
        return

    section = document.getElementById("section").value.lower()

    teams = {
        "emerald": "The Green Giants",
        "ruby": "The Red Bulldogs",
        "sapphire": "The Blue Man Group",
        "topaz": "The Yellow Cab Restaurant"
    }

    if section == "emerald":
        image.innerHTML = '<img src="https://www.mashed.com/img/gallery/13-facts-to-know-before-buying-green-giant-vegetables-again/l-intro-1665717296.jpg" class="img-fluid rounded">'
    elif section == "ruby":
        image.innerHTML = '<img src="https://thumbs.dreamstime.com/b/bulldog-red-annimal-head-logo-mascot-icon-vector-angry-apparel-artwork-badge-bikers-path-bulldog-chopper-clothing-culture-custom-162200802.jpg" class="img-fluid rounded">'
    elif section == "sapphire":
        image.innerHTML = '<img src="https://media.lasvegasweekly.com/img/photos/2025/06/04/main__LVW_BMG_Anniversary_317_FINAL_t1200.png" class="img-fluid rounded">'
    elif section == "topaz":
        image.innerHTML = '<img src="https://upload.wikimedia.org/wikipedia/en/f/f6/Yellow_Cab_Pizza_Logo.svg" class="img-fluid rounded">'

    display(
        f"Congratulations {fname} {lname}!\nYou are part of {teams.get(section)}!",
        target="output"
    )
