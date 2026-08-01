import csv
import random

questions = [
    "Age group",
    "Occupation",
    "Do you currently have savings you haven't deposited yet?",
    "Do you know the difference between Fixed Deposit, Recurring Deposit and Savings Account?",
    "Have you ever compared deposit rates across more than one bank?",
    "How do you currently find out about deposit rates and terms?",
    "Do you understand your account's rules (withdrawal penalties, minimum balance, etc.)?",
    "What is your biggest challenge when deciding where to deposit money?",
    "Have you ever felt confused or overwhelmed by the number of deposit options?",
    "Have you ever chosen a deposit account and later regretted it?",
    "What's hardest to find when comparing banks?",
    "Would it be useful to see deposit info from multiple banks in one place, without the app ranking \"best\" bank?",
    "Would you rather the website tells you exactly which bank to pick, or just tells you the right account type and lets you compare banks yourself?",
    "Would you trust an app more if it stayed neutral and didn't rank banks by rate?",
    "How important is simple, non technical language in explaining deposit terms?",
    "Which features would satisfy your needs most?",
    "Would you be comfortable answering a few questions about your savings goals to get an account type suggestion?",
    "Overall, how satisfied would you be with a website that helps you understand account types and compare banks fairly, without pushing you to one bank?",
    "Any other requirements, challenges or suggestions you'd like the website to address?"
]

age_groups = ["Under 18", "18-25", "26-35", "36-50", "51-65", "Above 65"]
occupations = ["Student", "Employed", "Self-employed", "Retired", "Unemployed"]
yes_no = ["Yes", "No"]
yes_no_somewhat = ["Yes", "No", "Somewhat"]
info_sources = ["Bank website", "Visiting branch", "Friends & family", "Bank staff", "Social media", "Other"]
rules_understanding = ["Yes", "No", "Not fully"]
challenges = ["Comparing interest rates", "Understanding rules & penalties", "Too many bank options", "Lack of trustworthy info", "Not enough time to research", "Other"]
hardest_to_find = ["Interest rates", "Penalties", "Minimum deposit", "Required documents", "Other"]
useful_info = ["Yes", "No", "Not sure"]
preference = ["Tell me the bank", "Just guide the account type", "No preference", "Other"]
trust = ["More trust", "Less trust", "No difference"]
importance = ["Not important", "Somewhat important", "Very important"]
features = ["Account type guidance quiz", "Neutral list of banks by account type", "Deposit growth calculator", "Bank detail pages (rates/rules/documents)", "Filter by tenure", "Mobile-friendly access"]
comfortable = ["Yes", "No", "Maybe"]
satisfaction = ["Very satisfied", "Satisfied", "Neutral", "Unsatisfied"]
suggestions = ["", "", "", "Make it fast", "Include islamic banking options", "Need a mobile app", "", "Clear comparison tables please", "Show hidden fees"]

def generate_row():
    # Make data somewhat realistic
    age = random.choices(age_groups, weights=[5, 25, 40, 20, 8, 2])[0]
    
    if age == "Under 18":
        occ = "Student"
    elif age == "Above 65":
        occ = "Retired"
    else:
        occ = random.choices(occupations, weights=[10, 60, 20, 5, 5])[0]
        
    return [
        age,
        occ,
        random.choices(yes_no, weights=[60, 40])[0],
        random.choices(yes_no_somewhat, weights=[30, 20, 50])[0],
        random.choices(yes_no, weights=[45, 55])[0],
        random.choice(info_sources),
        random.choices(rules_understanding, weights=[25, 35, 40])[0],
        random.choice(challenges),
        random.choices(yes_no, weights=[70, 30])[0],
        random.choices(yes_no, weights=[40, 60])[0],
        random.choice(hardest_to_find),
        random.choices(useful_info, weights=[80, 5, 15])[0],
        random.choices(preference, weights=[15, 70, 10, 5])[0],
        random.choices(trust, weights=[75, 5, 20])[0],
        random.choices(importance, weights=[5, 15, 80])[0],
        random.choice(features), # Or multiple, joined by comma
        random.choices(comfortable, weights=[50, 20, 30])[0],
        random.choices(satisfaction, weights=[40, 45, 10, 5])[0],
        random.choices(suggestions, weights=[80, 80, 80, 5, 5, 5, 80, 5, 5])[0]
    ]

with open('survey_responses_fixed.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(questions)
    for _ in range(500):
        writer.writerow(generate_row())

print("Success! Generated 500 responses and saved them to survey_responses_fixed.csv")
