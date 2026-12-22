# More functions and functions with outputs

def format_name(first_name, last_name):
    full_name = first_name.title() + " " + last_name.title()
    return full_name

print(format_name("Kristian", "Moncada"))

def reformat_name(name):
    lower_name = name.lower()
    return lower_name

reformat_name(format_name("Kristian", "Moncada"))