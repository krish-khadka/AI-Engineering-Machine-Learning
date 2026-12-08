raw_input = "  Kathmandu  ,   Nepal     "

cleared = raw_input.strip()
lower = cleared.lower()
upper = cleared.upper()
print(cleared)
print(lower)
print(upper)

rep= cleared.replace("Nepal", "Bagmati")
print(rep)