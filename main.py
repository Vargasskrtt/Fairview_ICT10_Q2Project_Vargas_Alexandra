from pyscript import display, document

def fake_contact_submit(e):
    name = document.getElementById("contact_name").value.strip()
    email = document.getElementById("contact_email").value.strip()
    message = document.getElementById("contact_message").value.strip()

    if not name or not email or not message:
        display("Please fill out all fields.", target="contact_output")
        return

    display(f"Thank you, {name}! Your message has been received.", target="contact_output")
