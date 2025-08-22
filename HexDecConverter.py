#def hedx_converter (hex_to_dec):
import time
hex_to_dec = {
    '0': 0,  '1': 1,  '2': 2,  '3': 3,
    '4': 4,  '5': 5,  '6': 6,  '7': 7,
    '8': 8,  '9': 9,  'A':10,  'B':11,
    'C':12,  'D':13,  'E':14,  'F':15
}
time.sleep(1.2) 
print(' ')
print('============================================================================')
time.sleep(1.2) 
print('This is a Hex code to Decimal RGB Generator, translating hex values into TeXstudio code foramt.')
print(' ')
time.sleep(1.2) 
print("Enter the Hex Code in the form '#A1B2C3' or 'A1B2C3' or in lowercase values.")
print('============================================================================')
print(' ')
time.sleep(1.2) 
while True:
    hex_value = input("Enter the Hex code: ").strip()
    hex_code = hex_value.lstrip('#').upper()  # Removes '(#Hashtag)'

    time.sleep(0.5) 
    if len(hex_code) < 6: # Checking the lengths of entered hex code
        print(' ')
        print('----------------------------------------------')
        print("Too short. Please enter a valid 6-digit Hex code.")
        continue
    elif len(hex_code) > 6:
        print(' ')
        print('----------------------------------------------')
        print("Too long. Please enter a valid 6-digit Hex code.")
        continue
    time.sleep(0.5) 
    # Check if all characters are valid hex digits
    if not all(c in '0123456789ABCDEF' for c in hex_code):
        print(' ')
        print('----------------------------------------------')
        print("The characters are Invalid. Please enter the correct Hex code containing only 0–9 and A–F, with the final digit being a numerical number.")
        print('----------------------------------------------')
        continue
    time.sleep(0.5) 
    # All checks passed
    print(' ')
    print('----------------------------------------------')
    print("The valid Hex code entered:", '#' + hex_code)
    print('----------------------------------------------')
    print(' ')
    time.sleep(1.2) 
    break

#R_hex=float(input("Enter the numerical value of your Red: "))
#G_hex=float(input("Enter the numerical value of your Green: "))
#B_hex=float(input("Enter the numerical value of your Blue: "))

# Extraction hex pairs between word spaces from 1-2, 2-4 & 5-6.
R_pair = hex_code[0:2]
G_pair = hex_code[2:4]
B_pair = hex_code[4:6]

#Now converting value=(A in decimal)×16+(B in decimal)
R2 = hex_to_dec[R_pair[0]] * 16 + hex_to_dec[R_pair[1]]
G2 = hex_to_dec[G_pair[0]] * 16 + hex_to_dec[G_pair[1]]
B2 = hex_to_dec[B_pair[0]] * 16 + hex_to_dec[B_pair[1]]

#Converting into standardised decimal Hex Format:
R_conversion =R2/255
G_conversion =G2/255
B_conversion= B2/255
time.sleep(1.2) 
print('============================================================================')
print(' ')
time.sleep(1.2) 
print('The Decimal RGB Values are:')
print(f"R: {R2} -> {R_conversion:.4f}")
print(f"G: {G2} -> {G_conversion:.4f}")
print(f"B: {B2} -> {B_conversion:.4f}")
#Hex:  0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F
#Dec:  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
time.sleep(1.2) 
print(' ')
print('============================================================================')
time.sleep(1.2) 
print('RGB Values in TeX format:')
print(f"\\definecolor{{mycolor}}{{rgb}}{{ {R_conversion:.4f}, {G_conversion:.4f}, {B_conversion:.4f} }} ")
