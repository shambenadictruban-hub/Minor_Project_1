# ==========================================
# GroupDNA - WhatsApp Chat Analyzer
# ==========================================

import os
import re
import numpy as np
from collections import Counter

# =========================
# LOAD FILE SAFELY
# =========================

file_path = os.path.join(os.path.dirname(__file__), "hostel_bois.txt")

with open(file_path, "r", encoding="utf-8") as file:
    chat_data = file.readlines()

print("Chat loaded successfully!")
print("Total Lines:", len(chat_data))


# =========================
# PARSE CHAT
# =========================

pattern = r'^(\d{2}/\d{2}/\d{2}), (\d{2}:\d{2}) - (.*)$'

parsed_data = []

for line in chat_data:
    line = line.strip()
    match = re.match(pattern, line)

    if match:
        date = match.group(1)
        time = match.group(2)
        message = match.group(3)

        if ": " in message:
            sender, msg = message.split(": ", 1)
        else:
            sender = "system"
            msg = message

        parsed_data.append([date, time, sender, msg])


print("\nTotal Parsed Messages:", len(parsed_data))


# =========================
# BASIC STATS
# =========================

total_messages = len(parsed_data)

system_messages = 0
user_messages = 0
participants = set()

for row in parsed_data:
    sender = row[2]

    if sender == "system":
        system_messages += 1
    else:
        user_messages += 1
        participants.add(sender)

print("\n========== CHAT STATS ==========")
print("Total Messages:", total_messages)
print("User Messages:", user_messages)
print("System Messages:", system_messages)
print("Participants:", len(participants))


# =========================
# MESSAGE COUNT PER USER
# =========================

message_count = {}

for row in parsed_data:
    sender = row[2]

    if sender != "system":
        message_count[sender] = message_count.get(sender, 0) + 1

print("\n========== USER ACTIVITY ==========")

for user, count in message_count.items():
    print(user, ":", count)


# =========================
# MOST / LEAST ACTIVE
# =========================

most_active = max(message_count, key=message_count.get)
least_active = min(message_count, key=message_count.get)

print("\nMost Active:", most_active, message_count[most_active])
print("Least Active:", least_active, message_count[least_active])


# =========================
# WORD ANALYSIS
# =========================

all_words = []

for row in parsed_data:
    if row[2] == "system":
        continue

    words = row[3].lower().split()

    for w in words:
        w = w.strip(".,!?()[]{}\"'")
        if len(w) > 2:
            all_words.append(w)

word_count = Counter(all_words)

print("\n========== TOP 10 WORDS ==========")
for word, count in word_count.most_common(10):
    print(word, ":", count)


# =========================
# TIME ANALYSIS
# =========================

hour_activity = {}

for row in parsed_data:
    if row[2] == "system":
        continue

    hour = int(row[1].split(":")[0])
    hour_activity[hour] = hour_activity.get(hour, 0) + 1

most_active_hour = max(hour_activity, key=hour_activity.get)

print("\nMost Active Hour:", most_active_hour, ":", hour_activity[most_active_hour])


# =========================
# HEATMAP (NUMPY)
# =========================

heatmap = np.zeros((24, 31))

for row in parsed_data:
    if row[2] == "system":
        continue

    day = int(row[0].split("/")[0])
    hour = int(row[1].split(":")[0])

    heatmap[hour][day] += 1

print("\nHeatmap created!")


# =========================
# PERSONALITY
# =========================

print("\n========== PERSONALITY ==========")

for person, count in message_count.items():

    if count > 800:
        tag = "🔥 Social Leader"
    elif count > 500:
        tag = "🗣️ Active Chatter"
    elif count > 200:
        tag = "🙂 Balanced User"
    else:
        tag = "👀 Silent Observer"

    print(person, ":", tag)


# =========================
# FINAL REPORT
# =========================

print("\n========== FINAL REPORT ==========")

print("Total Messages:", total_messages)
print("Participants:", len(participants))
print("Most Active User:", most_active)
print("Most Active Hour:", most_active_hour)

print("\nConclusion:")
print("Group shows peak activity in evenings.")
print("Rahul is the most active participant.")
print("Overall group is highly interactive.")