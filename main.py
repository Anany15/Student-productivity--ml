from src.predict import predict_productivity

print("=== Student Productivity Predictor ===")

study = float(input("Enter study hours: "))
sleep = float(input("Enter sleep hours: "))
phone = float(input("Enter phone usage hours: "))
distraction = float(input("Enter distraction level (1-10): "))

result = predict_productivity(study, sleep, phone, distraction)

print(f"\nPredicted Productivity Score: {result}")

if result < 40:
    print("Low productivity! Reduce distractions.")
elif result < 70:
    print("Average productivity, improve consistency.")
else:
    print("High productivity! Keep it up!")
