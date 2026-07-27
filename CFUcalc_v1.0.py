#Automated calculation of Colony Forming Units in 1ml of sample plated on plate by Standard Plate Count method.
#Valid plate count is between 30 and 300 colonies.
#Valid count more than 300 is too numerous to count—TNTC ; plates with fewer than 30 colonies are too few to count—TFTC.

print("")
print("Hello, Microbiologist! Welcome to CFUcalc version 1.0, a Colony Forming Unit calculator.")
print("")
print("Please enter your valid plate count below. A valid plate count is between 30 and 300 colonies.")
print("")
while True:
    plate_input = input("Enter valid plate count here: ")
    if not plate_input.isdigit():
        print("Error! Enter a valid number")
        continue
    else:
        plate_count = int(plate_input)
        
    if plate_count <30:
        print("Error! Invalid plate count:TFTC")
    elif plate_count >300:
        print("Error! Invalid plate count:TNTC")
    if 30 <= plate_count <= 300:
        while True:    
            dilution_factinput = input("Enter dilution factor: ")
            if not dilution_factinput.isdigit():
                print("Error! Enter a valid Dilution factor")
                continue
            else:
                dilution_factor = int(dilution_factinput)
            if dilution_factor < 1:
                print("Error! Enter a valid dilution factor")
                continue
            while True:
                volume_in = input("Enter volume of dilution added to plate in mL: ")
                try:
                    volume = float(volume_in)
                    if volume <= 0:
                        print("Error! Enter a valid volume")
                        continue
                except:
                    print("Error! Enter a valid volume")
                    continue    
            
                CFU = int(plate_count * dilution_factor / volume)
                CFU_length = len(str(CFU))
                CFU_final = CFU_length - 1
                CFU_result = CFU / 10 ** CFU_final
                print("")
                print(f"{CFU_result} x 10^{CFU_final} CFU/mL")
                break
            print("")
            print("==End of calculation==")
            print("")
            break
        answer = input("Do you want to calculate another CFU? Y/N: ")
        if answer == "Y":
            continue
        if answer == "N":
            break