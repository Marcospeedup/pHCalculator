# ---- pHCalculator ----
def calculatepH(pH):

    if pH > 10 or pH < 4:
        return "VERY " + ("Alkali" if pH > 7 else "Acidic")
    elif pH == 7:
        return "Neutral"
    else:
        return "Alkali" if pH > 7 else "Acidic"

print("Running solution to calculatepH ...")
print("Assuming valid numeric input")
ph = float(input("What is the pH that you want to know about? "))
answerpH = calculatepH(ph)
print("The answer is: " + answerpH)
