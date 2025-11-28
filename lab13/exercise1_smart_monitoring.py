import time
def evaluate_sensor_input(temperature=None, motion_detected=None, door_open=None, light_level=None):
    print(f"\n📊 Evaluating sensor data:")
    if temperature is not None:
        print(f"  Temperature: {temperature}°C")
    if motion_detected is not None:
        print(f"  Motion Detected: {motion_detected}")
    if door_open is not None:
        print(f"  Door Open: {door_open}")
    if light_level is not None:
        print(f"  Light Level: {light_level}")
    if temperature is not None:
        if temperature > 28:
            print("💡 Action: Turning ON air conditioner.")
        elif temperature < 18:
            print("💡 Action: Turning ON heater.")
        else:
            print("💡 Action: Temperature is comfortable. No action needed.")
    if motion_detected and door_open:
        print("🚨 Alert: Motion detected while door is open! Possible intrusion.")
    elif motion_detected and light_level == 'low':
        print("💡 Action: Turning ON lights (motion detected in dark).")
    if door_open and temperature is not None and temperature > 30:
        print("🔔 Reminder: Door is open in hot weather. Consider closing it to save energy.")
    if not motion_detected and door_open:
        print("⚠️ Warning: Door is open but no motion — check for security.")
    if (temperature is None and motion_detected is None and door_open is None and light_level is None):
        print("❌ No valid input received.")

def diagnose_patient(age, symptoms, medical_history):
    print(f"\n🏥 Patient Analysis:")
    print(f"  Age: {age}, Symptoms: {symptoms}, History: {medical_history}")
    risk_level = "Low"
    diagnosis = []
    actions = []
    if age > 60:
        if 'chest_pain' in symptoms:
            risk_level = "CRITICAL"
            diagnosis.append("High risk cardiac event")
            actions.append("Call emergency services")
        elif 'shortness_of_breath' in symptoms:
            if 'diabetes' in medical_history or 'hypertension' in medical_history:
                risk_level = "High"
                diagnosis.append("Possible heart failure")
                actions.append("ER visit within 2 hours")
    if 'fever' in symptoms and 'cough' in symptoms:
        if 'shortness_of_breath' in symptoms:
            diagnosis.append("Possible pneumonia")
            actions.append("Get chest X-ray")
        else:
            diagnosis.append("Common flu")
            actions.append("Rest and hydrate")
    if not diagnosis:
        diagnosis.append("No critical patterns")
        actions.append("Monitor symptoms")
    print(f"🔍 Risk: {risk_level} | Diagnosis: {', '.join(diagnosis)}")
    for action in actions:
        print(f"  ➤ {action}")

def process_home_actions(temperature=None, motion=None, door=None, light=None):
    actions = []
    if temperature is not None:
        if temperature > 28:
            actions.append(("climate", "AC ON"))
        elif temperature < 18:
            actions.append(("climate", "Heater ON"))
    if motion and door:
        actions.append(("security", "ALERT: Intrusion detected"))
    elif motion and light == 'low':
        actions.append(("lighting", "Lights ON"))
    if door and not motion:
        actions.append(("security", "Door open without motion"))
    return actions

print("🏠 Smart Home Monitoring System Activated\n")
print("=" * 60)
evaluate_sensor_input(temperature=32)
evaluate_sensor_input(motion_detected=True, light_level='low')
evaluate_sensor_input(motion_detected=True, door_open=True)
evaluate_sensor_input(temperature=10, door_open=True, motion_detected=False)
evaluate_sensor_input(temperature=22, motion_detected=False, door_open=False, light_level='high')
print("\n" + "=" * 60)
print("🏥 Medical Diagnosis System Activated\n")
diagnose_patient(65, ['chest_pain'], ['hypertension'])
diagnose_patient(4, ['fever', 'rash'], [])
diagnose_patient(30, ['fever', 'cough'], [])
print("\n" + "=" * 60)
print("🔧 Function-Based Action System\n")
scenarios = [
    ("High Temp", process_home_actions(temperature=32)),
    ("Motion Dark", process_home_actions(motion=True, light='low')),
    ("Intrusion", process_home_actions(motion=True, door=True))
]
for name, actions in scenarios:
    print(f"\n{name}:")
    for category, action in actions:
        print(f"  [{category.upper()}] {action}")
print("\n✅ System monitoring complete.")
