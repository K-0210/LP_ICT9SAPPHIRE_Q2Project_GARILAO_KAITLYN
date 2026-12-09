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

non_metals = {element1:H, element2:C, element3:N, Element4:O, element5:P, element6:S, element7:Se, element8:F, element9:Cl, element10:Br, element11:I, element12:At, element13:Ts, element14:He, element15:Ne, element16:Ar, element17:Kr, element18:Xe, element19:Rn, element2:Og}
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
    <b>
