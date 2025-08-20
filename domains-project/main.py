import pandas as pd


# open source with Pool Name, Company Domain, E-mail columns
df = pd.read_csv("source.csv", usecols=["Pool Name", "Company Domain","E-mail"])
source_size = len(df)
print("Source read! ", source_size, " lines")

print(df.loc[0])
print()
print(df.loc[10955])
print()

count_not_NaN = 0
for x in range(source_size):
    if not pd.isnull(df.at[x, "Company Domain"]):
        count_not_NaN+=1

print("Number of lines with valid Company Domain value: ", count_not_NaN)



# create a dict mapping @xyz.com -> company_domain
email_domain_dict = {}
skipped_domains = ["gmail.com", "yahoo.com", "hotmail.com", "rocketmail.com"]
# for each row:
#   read Company Domain, if not NaN:
#       read email 
#       parse the domain -> email_domain @ 
#       skip if empty or @gmail.com or @yahoo.com
#       otherwise update the dict (email_domain, company_domain)
for i in range(source_size):
    company_domain = df.at[i, "Company Domain"]
    if not pd.isnull(company_domain):
        e_mail = df.at[i, "E-mail"]
        if not pd.isnull(e_mail):
            e_mail_domain = e_mail.split('@')[1]
            e_mail_domain = e_mail_domain.lower()
            if e_mail_domain not in skipped_domains:
                email_domain_dict.update({e_mail_domain : company_domain})

domains = email_domain_dict.items()

for val in domains:
    print(val)






# close source file
"""not to worry about in python"""



# open target file
target = pd.read_csv("target.csv")
target_size = len(target)

print("target read! number of lines in target: ", target_size)
# for each row:
#   if Company Name exists and there's a valid email and there's no Company Domain:
#     read email @
#     parse the domain -> email_domain
#     update the field with dict.get(email_domain)
#     (optional) if the domain is None, put something noticeable instead?
target_lines_to_update = 0
updated_lines = 0
weird_emails = 0
for i in range(target_size):
    company_name, company_domain, email = target.at[i, "COMPANY_Company"], target.at[i, "Company Domain"], target.at[i, "E-mail"]
    if ((not pd.isnull(company_name)) and (pd.isnull(company_domain)) and (not pd.isnull(email))):
        target_lines_to_update += 1
        if '@' in email:
            email_domain = email.split('@')[1]
            dict_domain = email_domain_dict.get(email_domain)
            if dict_domain:
                target.at[i, "Company Domain"] = dict_domain
                updated_lines += 1
        else:
            print("weird E-mail field value: ",  email)
            weird_emails += 1

print("row in need of update in target: ", target_lines_to_update)
print("actual updatable rows: ", updated_lines)
print("weird E-mail fields: ", weird_emails)

target.to_csv("output.csv", index=False)


# save new target file