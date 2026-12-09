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
    "H": ("Hydrogen", 1, 1.008),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Se": ("Selenium", 34, 78.971),
    "F": ("Fluorine", 9, 18.998),
    "Cl": ("Chlorine", 17, 35.45),
    "Br": ("Bromine", 35, 79.904),
    "I": ("Iodine", 53, 126.904),
    "At": ("Astatine", 85, 210),
    "Ts": ("Tennessine", 117, 294),
    "He": ("Helium", 2, 4.0026),
    "Ne": ("Neon", 10, 20.180),
    "Ar": ("Argon", 18, 39.948),
    "Kr": ("Krypton", 36, 83.798),
    "Xe": ("Xenon", 54, 131.293),
    "Rn": ("Radon", 86, 222),
    "Og": ("Oganesson", 118, 294)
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
