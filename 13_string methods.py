a = 'anJum KUmaR tArNi prasad tRiPaThY'
b = '!!! anjum  !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!'
c = '   '
print(len(a))                                          # 8 to find length of string
print(a.upper())                                       # 9 to convert whole string into capital letter
print(a.lower())                                       # 10 to convertwhole string into small letter
print(a.replace("anjum","gigachad"))                   # 11 it will replace all anjums with gigachad
print(b.strip('!'))                                    # 12 it will strip or remove only tailing objects not leading objects
print(b.strip('!'))                                    # 13 it will remove only tailing objects not leading objets
print(a.split(' '))                                    # 14 it will convert string into list by seperating them by ' '
print(a.capitalize())                                  # 15 it will make all 1st letter into capital letter
print(a.center(100))                                   # 16 it will add sapce at starting as per the given parameter
print(a.count('a'))                                    # 17 it will show given letter/word/alphabet is how many time repeated in one string
print(a.startswith('anJ'))                             # 18 it will show your data starts with given parameter or not, output will be boolean
print(a.startswith('u',3 ))                            # 19 starts with u from indexing no 3
print(a.endswith('ThY'))                               # 20 it will show your data ends with given parameter or not, output will be boolean
print(a.endswith('KU', 1, 8))                          # 21 ends with KU from indexing no 1 to 8
print(a.find('m'))                                     # 22 it will give indexing no. only  of 1st interaction as given in paramiter,and will show -1 if not available
print(a.index('m'))                                    # 23 same as find method but it will show error if parameter not found
print(a.isalnum())                                     # 24 if data consist of A-Z,a-z or 0-9 is true other than that is false
print(a.isalpha())                                     # 25 if data consist of A-Z,a-z is true other than that is false
print(a.islower())                                     # 26 data is in lowercase or anything other, output will be in true or false
print(a.isupper())                                     # 27 data is in uppercase or anything other, output will be in true or false
print(a.isprintable())                                 # 28 data is printable or not, eg:- \n is not printable
print(c.isspace())                                     # 29 is there is only wide spcae is present or not, a least 3 spaces or one tab space
print(a.istitle())                                     # 30 1st letter of each word is capital or not 
print(a.swapcase())                                    # 31 it will swap the cases, upper to small and samll to upper
print(a.title())                                       # 32 converts sentence into title
                                                      