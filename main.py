from history import save_scan
from detector import analyze_message


print("========================================")
print("          WELCOME TO SCAMSENSE")
print("     Suspicious Message Detector")
print("========================================")

message = input("\nEnter your message: ")

print("\nAnalysing message...")

result = analyze_message(message)

save_scan(message, result)

print("\n========== DETECTION RESULTS ==========")

if result["detected_keywords"]:

    for item in result["detected_keywords"]:
        print(
            f"Keyword: {item['keyword']} | "
            f"Category: {item['category']} | "
            f"Weight: {item['weight']}"
        )

else:
    print("No suspicious keywords detected.")

print("\n========== SCAM CATEGORIES ==========")

if result["detected_categories"]:

    for category in result["detected_categories"]:
        print(category)

else:
    print("No suspicious categories detected.")

print("\n========== RISK ASSESSMENT ==========")

print("Suspicion Score:", result["score"])
print("Risk Level:", result["risk_level"])

print("\n========================================")
print("             SCAN COMPLETED")
print("========================================")