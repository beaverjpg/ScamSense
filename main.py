print("========================================")
print("          WELCOME TO SCAMSENSE")
print("     Suspicious Message Detector")
print("========================================")

# Get message from the user
message = input("\nEnter your message: ")

# Convert message to lowercase
message = message.lower()

print("\nAnalysing message...")

# Organise suspicious keywords into categories
scam_categories = {
    "Phishing": ["password", "verify", "login"],
    "Banking Scam": ["bank", "account", "otp"],
    "Lottery Scam": ["winner", "prize", "lottery"],
    "Urgency Tactics": ["urgent", "immediately", "blocked"],
    "Financial Scam": ["profit", "returns", "investment"]
}

# Initialize suspicion score
score = 0

# Store detected categories
detected_categories = []

# Check keywords category by category
print("\n========== DETECTION RESULTS ==========")

for category, keywords in scam_categories.items():

    category_detected = False

    for word in keywords:

        if word in message:
            print("Suspicious keyword detected:", word)

            score += 1
            category_detected = True

    if category_detected:
        detected_categories.append(category)

# Display detected categories
print("\n========== SCAM CATEGORIES ==========")

if detected_categories:
    for category in detected_categories:
        print(category)
else:
    print("No suspicious categories detected.")

# Display suspicion score
print("\nSuspicion Score:", score)

# Classify risk level
print("\n========== RISK ASSESSMENT ==========")

if score == 0:
    print("Risk Level: LOW")

elif score <= 2:
    print("Risk Level: MEDIUM")

else:
    print("Risk Level: HIGH")

print("\n========================================")
print("             SCAN COMPLETED")
print("========================================")