"""
P1  |  Mon 14 Dec 2026  |  pause at Mosh 0:48:33, after: String Methods

WAP to build a college email id from the first name 'Rudraksh', the surname 'Mehta' and the
college 'tcet': the first name in lower case, a dot, the first letter of the surname in
lower case, then '@' + college + '.edu'. Print it with a formatted string, then print its
length, the first 4 letters of the first name, the position of '@' (find), whether 'tcet' is
in it (in), and the email with 'tcet' replaced by 'vit' in upper case.
"""
first='Rudraksh'
last='Mehta'
college='tcet'
concat= (f'{first.lower()}.{last.capitalize()}@{college}.edu')
print(concat)
print(len(concat))
print(first[0:5])
print(concat.find('@'))
print('tcet' in concat)
concat.replace('tcet','VIT')
print (concat)