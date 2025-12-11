human_years = int(input("Enter a number: "))

if human_years <=0:
    print("Error. Put a non negative number")
else:
    if human_years<=2:
        dog_years = human_years*10.5
    else:
        dog_years = 2*10.5+(human_years-2)*4

print(f"{human_years} human years is approximately {dog_years} dog years.")
