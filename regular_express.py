import re


########### Find Email #############################################

email_text = "Email me at hello@example.com or admin@test.com"

email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

found_emails = re.findall(email_pattern, email_text)

print(found_emails)




############# Find Phone number ########################################


phn_number_text = "Call me at (123) 456-7890 or 987-654-3210."

phone_pattern = r"\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}"


phn_number = re.findall(phone_pattern, phn_number_text)

print(phn_number)


################## Replace Text ######################################

text = "I love Python programming"

p = r'Python'

result = re.sub(p,'Java', text)

print(result)