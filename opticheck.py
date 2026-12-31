print('Welcome to OptiCheck!')

print('Begin entering your prescription below')

def prescription(laterality_and_lens, limit):
    while True: #begins loop 
            rx_input = input(f'Enter {laterality_and_lens}: ').strip() # enter value as string

            try: #code if no exception rises 
                rx = float(rx_input) # convert to float and then

                if rx % 0.25 != 0: # remainder means it's not a 0.25 step
                    print('Power must be in 0.25 steps, e.g. -1.25')
                elif rx == 0 or rx_input.startswith('+') or rx_input.startswith('-'):
                    if abs(rx) > limit:
                        print(f'Warning: {rx:+.2f} is unusually high. Please double-check.')
                    break
                else:
                    print("Please include either a '+' or '-' sign in front of the value")
            except ValueError: #if cant convert to float - this runs
                print('Please enter a number')
    return rx # value we want back 
        
def axis(axis_laterality):
    while True:
        try:
            axis_input=int(input(f'Enter {axis_laterality} Axis: '))
            if axis_input >= 1 and axis_input <= 180:
                break # ends this loops
            elif axis_input == 0:
                axis_input = 180
                break
            else: 
                print('Enter an axis between 1 and 180') 
        except ValueError: 
            print('Please enter a number')
    return axis_input 

def difference(right_lens, left_lens, lens):
    lens_difference = abs(right_lens - left_lens) #abs gives positive value regardless 
    if lens_difference > 2:
        print(f'Warning: Large difference between right and left {lens}. Please check.')

def show(eye, sph, cyl, eye_axis):
    if cyl == 0:
        print(f'{eye}: {sph:+.2f} DS')
    else:
        print(f'{eye}: {sph:+.2f} / {cyl:+.2f} x {eye_axis}') # + keeps the plus sign visible

def enter_eye(side):
    sph = prescription(f'{side} eye sphere', 20)
    cyl = prescription(f'{side} eye cyl', 6)
    if cyl != 0:
        eye_axis = axis(f'{side} eye')
    else:
        eye_axis = None # no cyl, so no axis
    return sph, cyl, eye_axis

fix = 'both' # first time round, enter both eyes

while True:
    if fix in ('r', 'both'):
        right_sph, right_cyl, right_axis = enter_eye('Right')
    if fix in ('l', 'both'):
        left_sph, left_cyl, left_axis = enter_eye('Left')

    difference(right_sph, left_sph, 'sphere')
    difference(right_cyl, left_cyl, 'cyl')

    if (right_sph > 0 and left_sph < 0) or (right_sph < 0 and left_sph > 0):
        print('Warning: the prescription entered is antimetropic')

    if (right_cyl > 0 and left_cyl < 0) or (right_cyl < 0 and left_cyl > 0):
        print('Warning: one eye is in plus cyl and the other in minus cyl. Please check.')

    show('Right eye', right_sph, right_cyl, right_axis)
    show('Left eye', left_sph, left_cyl, left_axis)

    answer = input('Submit prescription? y/n: ').strip().lower()
    while answer not in ('y', 'n'):
        answer = input('Please enter y or n: ').strip().lower()

    if answer == 'y':
        print('Prescription submitted')
        break

    fix = input('Which eye needs correcting? r/l/both: ').strip().lower()
    while fix not in ('r', 'l', 'both'):
        fix = input('Please enter r, l or both: ').strip().lower()
