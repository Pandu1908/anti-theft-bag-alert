opened = input("Was the bag opened? (yes/no): ").lower()

if opened == "yes":
    print("🚨 ALERT! Unauthorized bag opening detected!")
    print("📱 Please check your belongings.")
else:
    print("🔒 Bag is secure.")
