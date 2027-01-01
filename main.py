#print("================================")
#print("     JOB APPLICATION TRACKER")
#print("================================")

#company = input("Enter company name: ")
#job_title = input("Enter job title: ")
#status = input("Enter application status: ")
#try:
 #   age = int(input("Enter your age: "))
  #  next_year = age + 1

#except ValueError:
 #   print("Invalid input! Please enter a valid number.")
#else:
 #   print("Next yaer, you will be:", next_year)
  #  print("Great! you entered a valid age.")
#days_waiting = int(input("How many days have you been waiting? "))
#application_year = 2026
#is_remote = True

#print("\n========== APPLICATION ==========")
#print("Company:", company)
#print("Job Title:", job_title)
#print("Status:", status)
#print("Application year:", application_year)
#print("Remote position:", is_remote)
#print("days_waiting: ", days_waiting)

#print(type(company))
#print(type(application_year))
#print(type(is_remote))
#print(type(days_waiting))
#print("================================")

#print("================================")
#print("     JOB APPLICATION TRACKER")
#print("================================")

#company = input("Enter company name: ")
#job_title = input("Enter job title: ")

#print("\nChoose your application status:")
#print("1. Applied")
#print("2. Interview")
#print("3. Rejected")
#print("4. Accepted")

#choice = input("Enter your choice (1-4): ")

#if choice == "1":
 #   status = "Applied"
#elif choice == "2":
 #   status = "Interview"
#elif choice == "3":
 #   status = "Rejected"
#elif choice == "4":
 #   status = "Accepted"
#else:
 #   status = "Unknown"

#print("\n========== APPLICATION ==========")
#print("Company:", company)
#print("Job Title:", job_title)
#print("Status:", status)
#print("================================")

#print("================================")
#print("     JOB APPLICATION TRACKER")
#print("================================")

#company = input("Enter company name: ")
#job_title = input("Enter job title: ")
#print("Choose application status:")
#print("1. Applied")
#print("2. Interview")
#print("3. Rejected")
#print("4. Accepted")
#while True:
#    choice = input("Enter your choice (1 to 4): ")
#    if choice in ["1", "2", "3", "4"]:
#        break
#   else:
#        print("invalid number!!!")#

#if choice == "1":
#    status = "Applied"
#elif choice == "2":
#    status = "Interview"
#elif choice == "3":
#    status = "Rejected"
#elif choice == "4":
#    status = "Accepted"#

#print("\n========== APPLICATION ==========")
#print("Company:", company)
#print("Job Title:", job_title)
#print("Status:", status)
#print("================================")

#application = {
 #   "company": "OpenAI",
  #  "job_title": "AI Engineer",
   # "status": "Applied"
#}

#application["country"] = "Morocco"
#application["salary"] = 12000

#print(application["country"])
#print(application["salary"])
applications = []

def display_application(application):
    print("Company:", application["company"])
    print("Job Title:", application["job_title"])
    print("Status:", application["status"])
    print("==============================")

def get_application_status():
    print("Choose application status:")
    print("1. Applied")
    print("2. Interview")
    print("3. Rejected")
    print("4. Accepted")

    while True:
            choice = input("Enter your choice (1 to 4): ")
            if choice == "1":
                return "Applied"
            elif choice == "2":
                return "Interview"
            elif choice == "3":
                return "Rejected"
            elif choice == "4":
                return "Accepted"
            else:
                print("Invalid number!!!")
    
def create_application():
    company = input("Enter company name: ").strip()
    job_title = input("Enter job title: ").strip()
    status = get_application_status()

    return {
            "company": company,
            "job_title": job_title,
            "status": status
    }

def display_all_applications(applications):
     for application in applications:
        display_application(application)
        
     print("Total applications:", len(applications))

def search_application(applications, company_name):
    for app in applications:
        if app["company"].lower() == company_name.strip().lower():
            return app

    return None

def update_application(applications, company_name):
    app = search_application(applications, company_name)
    if app is None:
        return False
    new_status = get_application_status()
    app["status"] = new_status
    return True

def delete_application(applications, company_name):
    app = search_application(applications, company_name)
    if app is None:
        return False
    applications.remove(app)
    return True

while True:
        print("\n=================================")
        print("      JOB APPLICATION TRACKER")
        print("==================================")
        print("1. Add application")
        print("2. View all applications")
        print("3. Search application")
        print("4. Update application")
        print("5. Delete application")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            application = create_application()
            applications.append(application)
            print("Application added successfully!")

        elif choice == "2":
            display_all_applications(applications)

        elif choice == "3":
            company_name = input("Enter company name to search: ").strip()
            result = search_application(applications, company_name)
            if result is None:
                print("No application found.")
            else:
                print("\n========= SEARCH RESULT ==========")
                display_application(result)

        elif choice == "4":
            company_name = input("Enter company name to update: ").strip()
            updated = update_application(applications, company_name)
            if updated:
                print("Status updated successfully!")
            else:
                print("No application found to update.")

        elif choice == "5":
            company_name = input("Enter company name to delete: ").strip()
            deleted = delete_application(applications,company_name)
            if deleted:
                print("Application deleted successfully!")
            else:
                print("No application found to delete.")

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 6.")