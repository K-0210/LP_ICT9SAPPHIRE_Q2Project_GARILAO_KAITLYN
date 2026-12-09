from pyscript import display, document

def candidate_checker(e):
    club_members = ['Mia Padillo', 'Jade Saquido', 'Athena Silva', 'Ninah Lim', 'Kaitlyn Garilao', 'Sage Aguinaldo', 'Olivia Lopez', 'Maverice Catisag', 'Kate Dela Calzada', 'Constance Magday']
    small_letters = [name.lower() for name in club_members]
    f_name = document.getElementById('first_name').value
    l_name = document.getElementById('last_name').value
    candidate = f_name + ' ' + l_name
    member_checker = candidate in club_members or candidate.lower() in small_letters

    messages = (f'Sorry {candidate}, your name is not on the list!',
                f'Congratulations {candidate}! You are now part of the Cosmic Writers Guild!')

    document.getElementById('result').innerHTML =messages[member_checker]


from pyscript import display, document

non_metals = {
    "Hydrogen": ("H", 1, 1.008),
    "Carbon": ("C", 6, 12.011),
    "Nitrogen": ("N", 7, 14.007),
    "Oxygen": ("O", 8, 15.999),
    "Phosphorus": ("P", 15, 30.974),
    "Sulfur": ("S", 16, 32.06),
    "Selenium": ("Se", 34, 78.971),
    "Fluorine": ("F", 9, 18.998),
    "Chlorine": ("Cl", 17, 35.45),
    "Bromine": ("Br", 35, 79.904),
    "Iodine": ("I", 53, 126.904),
    "Astatine": ("At", 85, 210),
    "Tennessine": ("Ts", 117, 294),
    "Helium": ("He", 2, 4.0026),
    "Neon": ("Ne", 10, 20.180),
    "Argon": ("Ar", 18, 39.948),
    "Krypton": ("Kr", 36, 83.798),
    "Xenon": ("Xe", 54, 131.293),
    "Radon": ("Rn", 86, 222),
    "Oganesson": ("Og", 118, 294)
}


from pyscript import display, document

non_metals = {
    "Hydrogen": ("H", 1, 1.008),
    "Carbon": ("C", 6, 12.011),
    "Nitrogen": ("N", 7, 14.007),
    "Oxygen": ("O", 8, 15.999),
    "Phosphorus": ("P", 15, 30.974),
    "Sulfur": ("S", 16, 32.06),
    "Selenium": ("Se", 34, 78.971),
    "Fluorine": ("F", 9, 18.998),
    "Chlorine": ("Cl", 17, 35.45),
    "Bromine": ("Br", 35, 79.904),
    "Iodine": ("I", 53, 126.904),
    "Astatine": ("At", 85, 210),
    "Tennessine": ("Ts", 117, 294),
    "Helium": ("He", 2, 4.0026),
    "Neon": ("Ne", 10, 20.180),
    "Argon": ("Ar", 18, 39.948),
    "Krypton": ("Kr", 36, 83.798),
    "Xenon": ("Xe", 54, 131.293),
    "Radon": ("Rn", 86, 222),
    "Oganesson": ("Og", 118, 294)
}



from pyscript import display, document

non_metals = {
    "Hydrogen": ("H", 1, 1.008),
    "Carbon": ("C", 6, 12.011),
    "Nitrogen": ("N", 7, 14.007),
    "Oxygen": ("O", 8, 15.999),
    "Phosphorus": ("P", 15, 30.974),
    "Sulfur": ("S", 16, 32.06),
    "Selenium": ("Se", 34, 78.971),
    "Fluorine": ("F", 9, 18.998),
    "Chlorine": ("Cl", 17, 35.45),
    "Bromine": ("Br", 35, 79.904),
    "Iodine": ("I", 53, 126.904),
    "Astatine": ("At", 85, 210),
    "Tennessine": ("Ts", 117, 294),
    "Helium": ("He", 2, 4.0026),
    "Neon": ("Ne", 10, 20.180),
    "Argon": ("Ar", 18, 39.948),
    "Krypton": ("Kr", 36, 83.798),
    "Xenon": ("Xe", 54, 131.293),
    "Radon": ("Rn", 86, 222),
    "Oganesson": ("Og", 118, 294)
}

def element_checker(e):
    document.getElementById('result').innerHTML = " "
    element1 = document.getElementById('element_name').value.strip().title()
    # Using .get() - no if statement
    result = non_metals.get(
        element1,
        ("Element not found", "-", "-")
    )
    document.getElementById('result').innerHTML = f"""
    <b>Symbol:</b> {element1}<br>
    <b>Element:</b> {result[0]}<br>
    <b>Atomic Number:</b> {result[1]}<br>
    <b>Atomic Mass:</b> {result[2]}
    """
