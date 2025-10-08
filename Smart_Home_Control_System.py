# ==============================================
# SMART HOME CONTROL SIMULATOR v13.1
# Final Edition — Style B Table, No Imports
# ==============================================
# - Restored Style B table (aligned columns)
# - Full modes: Normal, Away, Sleep, Energy Saver, Guest, Emergency,
#   Testing, Nature, General
# - Mode selection both per-room and global
# - AC <-> Door mutual safety popup everywhere
# - Security system auto-applies Emergency and locks changes until disarmed
# - Intrusion simulation: alarm, blinking prints, police prompt
# - Security status uses symbol + descriptive text
# ==============================================

class SmartHome:
def __init__(self):
self.rooms = {
            "Bedroom 1": {"Lights": "ON", "Fan": "ON", "AC": "OFF", "Door": "LOCKED"},
            "Bedroom 2": {"Lights": "ON", "Fan": "ON", "AC": "OFF", "Door": "LOCKED"},
            "Drawing Room": {"Lights": "OFF", "Fan": "OFF", "AC": "OFF", "Door": "LOCKED"},
            "Lawn": {"Lights": "ON", "Fan": "OFF", "AC": "OFF", "Door": "LOCKED"},
        }
self.main_gate = "LOCKED"
self.global_mode = "Normal"
self.room_modes = {room: "Normal" for room in self.rooms}

        # Security
self.security_armed = False
self.alarm_active = False
self.security_threat = False
self.security_log = ""

        # Symbols
self.symbols = {
            "ON": "🟢 ON",
            "OFF": "🔴 OFF",
            "LOCKED": "🔒 Closed",
            "UNLOCKED": "🔓 Open",
        }

        # Modes & their symbols
self.mode_symbols = {
            "Normal": "🏡",
            "Away": "🧳",
            "Sleep": "🌙",
            "Energy Saver": "🌱",
            "Guest": "🧑🤝🧑",
            "Emergency": "🚨",
            "Testing": "🧪",
            "Nature": "🌳",
            "General": "⚙️",
        }

    # -------------------------
defshow_menu(self):
        print("\n=== 🏠 SMART HOME CONTROL PANEL v13.1 ===")
        print("1. View All Status")
        print("2. Control a Specific Room")
        print("3. Change Room Mode")
        print("4. Lock/Unlock Door")
        print("5. Open/Close Main Gate")
        print("6. Emergency Mode (All OFF)")
        print("7. Testing Mode (All ON)")
        print("8. Nature Mode")
        print("9. Security System (Arm/Disarm & Theft Simulation)")
        print("10. Change Global Mode")
        print("11. Away Mode")
        print("12. Guest Mode")
        print("13. Sleep Mode")
        print("14. Exit")
        print("===================================")

    # -------------------------
    # Style B table formatting (aligned columns)
defdraw_table(self):
        print("\n=============== 🏠 SMART HOME DASHBOARD ===============")
        print(f"{'Room':<15} | {'Mode':<11} | {'Light':<8} | {'Fan':<6} | {'AC':<6} | {'Door':<11}")
        print("-" * 73)
        for room, dev in self.rooms.items():
rm = self.room_modes.get(room, "Normal")
mode_str = f"{self.mode_symbols.get(rm, '')} {rm}"
            print(f"{room:<15} | {mode_str:<11} | {self.symbols[dev['Lights']]:<8} | "
                  f"{self.symbols[dev['Fan']]:<6} | {self.symbols[dev['AC']]:<6} | {self.symbols[dev['Door']]:<11}")
        print("-" * 73)
global_display = f"{self.mode_symbols.get(self.global_mode,'')} {self.global_mode}"
        print(f"🚪 Main Gate: {self.symbols[self.main_gate]}   🌙 Global Mode: {global_display}")
        print("-----------------------------------------------------")
sec_sym = "🟢" if not self.security_threat else "🔴"
sec_text = "SAFE — No Threat" if not self.security_threat else "THREAT DETECTED — Emergency Active!"
        print(f"🔐 Security: {sec_sym} {sec_text}   🔐 Armed: {'YES' if self.security_armed else 'NO'}   🚨 Alarm: {'ACTIVE' if self.alarm_active else 'OFF'}")
        if self.security_log:
            print("-----------------------------------------------------")
            print(self.security_log)
        print("=====================================================")

    # -------------------------
defselect_room(self):
        print("\nRooms:")
        for i, room in enumerate(self.rooms.keys(), start=1):
            print(f"{i}. {room}")
        choice = input("Select room number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(self.rooms):
            return list(self.rooms.keys())[int(choice) - 1]
        print("❌ Invalid selection!")
        return None

    # -------------------------
defwarn_ac_door(self, room):
        # Return True if warning printed
dev = self.rooms[room]
        if dev["AC"] == "ON" and dev["Door"] == "UNLOCKED":
            print(f"⚠️ {room}: AC is ON while door is OPEN — please close the door to maintain cooling!")
            return True
        return False

    # -------------------------
defcontrol_room(self):
        if self.security_armed or self.alarm_active:
            print("❌ System locked by Security — disarm to control devices.")
            return
        room = self.select_room()
        if not room:
            return
        while True:
dev = self.rooms[room]
            print(f"\n--- Controlling {room} ---")
            for i, (d, s) in enumerate(dev.items(), start=1):
                print(f"{i}. {d}: {self.symbols[s]}")
            print(f"{len(dev)+1}. Go Back")
ch = input("Select device to toggle: ").strip()
            if ch.isdigit() and 1 <= int(ch) <= len(dev):
                device = list(dev.keys())[int(ch)-1]

                # Pre-checks and popup warnings both ways
                if device == "Door" and dev["Door"] == "LOCKED" and dev["AC"] == "ON":
                    print("⚠️ Please shut the door otherwise cooling will not be maintained!")
                if device == "AC" and dev["Door"] == "UNLOCKED" and dev["AC"] == "OFF":
                    print("⚠️ Please close the door before turning ON the AC to maintain cooling!")

                # Toggle
                if device == "Door":
dev["Door"] = "UNLOCKED" if dev["Door"] == "LOCKED" else "LOCKED"
                    print(f"🚪 {room} door is now {self.symbols[dev['Door']]}")
elif device == "AC":
dev["AC"] = "ON" if dev["AC"] == "OFF" else "OFF"
                    print(f"❄️ AC in {room} is now {self.symbols[dev['AC']]}")
                else:
dev[device] = "OFF" if dev[device] == "ON" else "ON"
                    print(f"✅ {device} in {room} is now {self.symbols[dev[device]]}")
elifch == str(len(dev)+1):
self.draw_table()
                break
            else:
                print("❌ Invalid choice!")

    # -------------------------
defapply_mode_to_room(self, room, mode):
        # Apply device states for a single room according to mode
        if mode == "Normal":
self.rooms[room].update({"Lights":"ON", "Fan":"ON", "AC":"OFF", "Door":"LOCKED"})
elif mode == "Away":
self.rooms[room].update({"Lights":"OFF", "Fan":"OFF", "AC":"OFF", "Door":"LOCKED"})
elif mode == "Sleep":
self.rooms[room].update({"Lights":"OFF", "Fan":"ON", "AC":"ON", "Door":"LOCKED"})
elif mode == "Energy Saver":
self.rooms[room].update({"Lights":"OFF", "Fan":"ON", "AC":"OFF", "Door":"LOCKED"})
elif mode == "Guest":
self.rooms[room].update({"Lights":"ON", "Fan":"ON", "AC":"ON", "Door":"UNLOCKED"})
elif mode == "Nature":
self.rooms[room].update({"Lights":"ON", "Fan":"OFF", "AC":"OFF", "Door":"UNLOCKED"})
elif mode == "Emergency":
self.rooms[room].update({"Lights":"OFF", "Fan":"OFF", "AC":"OFF", "Door":"LOCKED"})
elif mode == "Testing":
self.rooms[room].update({"Lights":"ON", "Fan":"ON", "AC":"ON", "Door":"LOCKED"})
elif mode == "General":
self.rooms[room].update({"Lights":"ON", "Fan":"OFF", "AC":"OFF", "Door":"LOCKED"})

    # -------------------------
defchange_room_mode(self):
        if self.security_armed or self.alarm_active:
            print("❌ Mode changes are disabled while Security is active. Disarm first.")
            return
        room = self.select_room()
        if not room:
            return
        modes = list(self.mode_symbols.keys())
        print("\nSelect Mode:")
        for i, m in enumerate(modes, start=1):
            print(f"{i}. {self.mode_symbols[m]} {m}")
        choice = input("Enter mode number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(modes):
sel = modes[int(choice)-1]
self.room_modes[room] = sel
self.apply_mode_to_room(room, sel)
            print(f"✅ {room} set to {self.mode_symbols[sel]} {sel}")
            # After applying, check AC-door and warn if required
self.warn_ac_door(room)
self.draw_table()
        else:
            print("❌ Invalid mode selection!")

    # -------------------------
defdoor_control(self):
        if self.security_armed or self.alarm_active:
            print("❌ Door controls disabled while Security is active.")
            return
        while True:
            print("\n--- Door Lock/Unlock ---")
            for i, r in enumerate(self.rooms.keys(), start=1):
                print(f"{i}. {r} Door: {self.symbols[self.rooms[r]['Door']]}")
            print(f"{len(self.rooms)+1}. Go Back")
ch = input("Select room: ").strip()
            if ch.isdigit() and 1 <= int(ch) <= len(self.rooms):
                room = list(self.rooms.keys())[int(ch)-1]
                # If opening while AC ON, warn
                if self.rooms[room]["Door"] == "LOCKED" and self.rooms[room]["AC"] == "ON":
                    print("⚠️ Please shut the door otherwise cooling will not be maintained!")
self.rooms[room]["Door"] = "UNLOCKED" if self.rooms[room]["Door"] == "LOCKED" else "LOCKED"
                print(f"🚪 {room} door toggled to {self.symbols[self.rooms[room]['Door']]}")
elifch == str(len(self.rooms)+1):
self.draw_table()
                break
            else:
                print("❌ Invalid selection!")

    # -------------------------
defgate_control(self):
        if self.security_armed:
            print("❌ Main gate control disabled while Security is active.")
            return
self.main_gate = "UNLOCKED" if self.main_gate == "LOCKED" else "LOCKED"
        print(f"\n🚪 Main Gate toggled to {self.symbols[self.main_gate]}")
self.draw_table()

    # -------------------------
defapply_mode_to_all(self, mode):
        # Block if security active
        if self.security_armed or self.alarm_active:
            print("❌ Cannot change global mode while Security is active. Disarm first.")
            return
        warnings = []
self.global_mode = mode
        for r in self.rooms:
self.room_modes[r] = mode
self.apply_mode_to_room(r, mode)
            # If after applying there's AC ON & Door UNLOCKED, accumulate warning
            if self.rooms[r]["AC"] == "ON" and self.rooms[r]["Door"] == "UNLOCKED":
warnings.append(f"⚠️ {r}: AC ON but door OPEN — close the door to maintain cooling!")
        if mode == "Emergency":
self.main_gate = "LOCKED"
self.draw_table()
        for w in warnings:
            print(w)

defemergency_mode(self):
        print("\n🚨 Emergency activated (global) — All rooms Emergency)")
self.global_mode = "Emergency"
        for r in self.rooms:
self.room_modes[r] = "Emergency"
self.apply_mode_to_room(r, "Emergency")
self.main_gate = "LOCKED"
self.draw_table()

deftesting_mode(self):
        if self.security_armed:
            print("❌ Cannot start Testing while Security is active.")
            return
self.apply_mode_to_all("Testing")
        print("🧪 Testing mode applied — all devices ON (doors locked).")

defnature_mode(self):
        if self.security_armed:
            print("❌ Cannot start Nature while Security is active.")
            return
self.apply_mode_to_all("Nature")
        print("🌳 Nature mode applied — doors unlocked, ACs OFF.")

defgeneral_mode(self):
        if self.security_armed:
            print("❌ Cannot start General while Security is active.")
            return
self.apply_mode_to_all("General")
        print("⚙️ General mode applied.")

defaway_mode(self):
        if self.security_armed:
            print("❌ Cannot start Away while Security is active.")
            return
self.apply_mode_to_all("Away")
        print("🧳 Away mode applied.")

defguest_mode(self):
        if self.security_armed:
            print("❌ Cannot start Guest while Security is active.")
            return
self.apply_mode_to_all("Guest")
        print("🧑🤝🧑 Guest mode applied.")
        # After applying guest mode, warn per room where necessary
        for r in self.rooms:
self.warn_ac_door(r)

defsleep_mode(self):
        if self.security_armed:
            print("❌ Cannot start Sleep while Security is active.")
            return
self.apply_mode_to_all("Sleep")
        print("🌙 Sleep mode applied.")

    # -------------------------
defchange_global_mode_menu(self):
        if self.security_armed or self.alarm_active:
            print("❌ Cannot change global mode while Security is active. Disarm first.")
            return
        modes = list(self.mode_symbols.keys())
        print("\n--- Change Global Mode ---")
        for i, m in enumerate(modes, start=1):
            print(f"{i}. {self.mode_symbols[m]} {m}")
        print(f"{len(modes)+1}. Go Back")
ch = input("Select global mode: ").strip()
        if ch.isdigit() and 1 <= int(ch) <= len(modes):
sel = modes[int(ch)-1]
self.apply_mode_to_all(sel)
            print(f"✅ Global mode set to {self.mode_symbols[sel]} {sel}")
        else:
            print("Returning without changes.")

    # -------------------------
defsecurity_system(self):
        # Entering security menu applies Emergency immediately
        print("\n(Entering SECURITY) — Emergency behavior applied to all rooms now.")
        for r in self.rooms:
self.room_modes[r] = "Emergency"
self.apply_mode_to_room(r, "Emergency")
self.global_mode = "Emergency"
self.main_gate = "LOCKED"
self.draw_table()

        while True:
            print("\n🔐 SECURITY MENU")
            print("1. Arm / Disarm Security")
            print("2. Simulate Theft / Motion Trigger")
            print("3. Go Back")
ch = input("Select option: ").strip()
            if ch == "1":
self.security_armed = not self.security_armed
                if self.security_armed:
self.security_threat = False  # armed but not yet threat
                    print("🔐 Security ARMED — all rooms in Emergency; mode changes locked.")
                    # lock doors
                    for r in self.rooms:
self.rooms[r]["Door"] = "LOCKED"
self.main_gate = "LOCKED"
                else:
self.security_armed = False
self.security_threat = False
self.alarm_active = False
                    # restore Normal when disarmed
                    for r in self.rooms:
self.room_modes[r] = "Normal"
self.apply_mode_to_room(r, "Normal")
self.global_mode = "Normal"
                    print("🔓 Security DISARMED — normal operations restored.")
self.draw_table()
elifch == "2":
self.simulate_intrusion()
elifch == "3":
                print("Returning to main menu...")
                break
            else:
                print("❌ Invalid selection!")

    # -------------------------
defsimulate_intrusion(self):
        print("\n⚠️ Motion detected! Alarm sounding across all rooms!")
        if not self.security_armed:
            print("Security disarmed — no alarm triggered.")
            return

        # Trigger threat
self.alarm_active = True
self.security_threat = True
self.global_mode = "Emergency"
        # Set rooms to Threat/Emergency behavior
        for r in self.rooms:
self.room_modes[r] = "Emergency"
self.apply_mode_to_room(r, "Emergency")
self.rooms[r]["Lights"] = "ON"
self.rooms[r]["Door"] = "LOCKED"
self.main_gate = "LOCKED"

        print("🔊 Alarm sounding...")
        print("💡 All lights ON, all doors LOCKED.")
        # Blink simulation (print-only)
        for _ in range(3):
            print("💡 BLINK 💡")
        # After blinking set lights to OFF
        for r in self.rooms:
self.rooms[r]["Lights"] = "OFF"
        print("💡 All lights OFF — area secured (post-alert).")

        call = input("📞 Do you want to call police? (y/n): ").strip().lower()
        if call == "y":
            print("👮 Police have been alerted! (Simulated)")
self.security_log = "⚠️ Intrusion detected — police alerted (simulated)."
        else:
            print("🚨 Alarm remains active, no police call made.")
self.security_log = "⚠️ Intrusion detected — no police call made."

self.draw_table()

    # -------------------------
def run(self):
        print("\n🏡 Welcome to SMART HOME CONTROL SIMULATOR v13.1 🏡")
        while True:
self.show_menu()
            choice = input("Enter your choice: ").strip()

            # If security is armed, block all choices except view status and security menu
            if self.security_armed and choice not in ["1", "9", "14"]:
                print("⚠️ System locked by Security. Disarm first or go to Security menu.")
                continue

            if choice == "1":
self.draw_table()
elif choice == "2":
self.control_room()
elif choice == "3":
self.change_room_mode()
elif choice == "4":
self.door_control()
elif choice == "5":
self.gate_control()
elif choice == "6":
self.emergency_mode()
elif choice == "7":
self.testing_mode()
elif choice == "8":
self.nature_mode()
elif choice == "9":
self.security_system()
elif choice == "10":
self.change_global_mode_menu()
elif choice == "11":
self.away_mode()
elif choice == "12":
self.guest_mode()
elif choice == "13":
self.sleep_mode()
elif choice == "14":
                print("Exiting Smart Home System... Goodbye!")
                break
            else:
                print("❌ Invalid choice! Please try again.")


# Run program
if __name__ == "__main__":
    home = SmartHome()
home.run()
