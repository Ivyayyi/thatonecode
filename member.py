<<<<<<< HEAD

name = input("Enter your real name, member: ")
tool = input("Enter your favorite tool: ")

badge_number = 7
speed_rating = 9.5
service_count = 12
height_m = 1.65
is_active = True

print("Name:", name, "-> type:", type(name))
print("Tool:", tool, "-> type:", type(tool))
print("Badge Number:", badge_number, "-> type:", type(badge_number))
print("Speed Rating:", speed_rating, "-> type:", type(speed_rating))
print("Service Count:", service_count, "-> type:", type(service_count))
print("Height (m):", height_m, "-> type:", type(height_m))
print("Is Active:", is_active, "-> type:", type(is_active))

badge_number_text = str(badge_number)
service_count_text = str(service_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print("Badge Number as text:", badge_number_text, "-> type:", type(badge_number_text))
print("Service Count as text:", service_count_text, "-> type:", type(service_count_text))
print("Speed Rating as text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("Status as text:", status_text, "-> type:", type(status_text))

first_three = name[0:4]
last_letter = name[-1:]
member_name = first_three + last_letter
print("First 4 letters of name:", first_three)
print("Last letter of name:", last_letter)
print("Member Name:", member_name)

reversed_tool = tool[::-1]
print("Reversed Tool Name:", reversed_tool)

badge_line_1 = "MEMBER " + member_name.upper()
badge_line_2 = "ID: " + badge_number_text + " | SERVICES: " + service_count_text
badge_line_3 = "SPEED: " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "Tool Usage number: " + reversed_tool.upper()

print("----- CLUB MEMBER BADGE ------")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("◡◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◡")
=======

name = input("Enter your real name, member: ")
tool = input("Enter your favorite tool: ")

badge_number = 7
speed_rating = 9.5
service_count = 12
height_m = 1.65
is_active = True

print("Name:", name, "-> type:", type(name))
print("Tool:", tool, "-> type:", type(tool))
print("Badge Number:", badge_number, "-> type:", type(badge_number))
print("Speed Rating:", speed_rating, "-> type:", type(speed_rating))
print("Service Count:", service_count, "-> type:", type(service_count))
print("Height (m):", height_m, "-> type:", type(height_m))
print("Is Active:", is_active, "-> type:", type(is_active))

badge_number_text = str(badge_number)
service_count_text = str(service_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print("Badge Number as text:", badge_number_text, "-> type:", type(badge_number_text))
print("Service Count as text:", service_count_text, "-> type:", type(service_count_text))
print("Speed Rating as text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("Status as text:", status_text, "-> type:", type(status_text))

first_three = name[0:4]
last_letter = name[-1:]
member_name = first_three + last_letter
print("First 4 letters of name:", first_three)
print("Last letter of name:", last_letter)
print("Member Name:", member_name)

reversed_tool = tool[::-1]
print("Reversed Tool Name:", reversed_tool)

badge_line_1 = "MEMBER " + member_name.upper()
badge_line_2 = "ID: " + badge_number_text + " | SERVICES: " + service_count_text
badge_line_3 = "SPEED: " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "Tool Usage number: " + reversed_tool.upper()

print("----- CLUB MEMBER BADGE ------")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("◡◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◽◡")
>>>>>>> 12cff126ebbb331c57b2caaf3dd5b3d3449551c1
