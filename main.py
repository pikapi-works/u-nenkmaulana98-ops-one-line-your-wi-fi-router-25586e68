"""Wi-Fi router confession entry, in the router's own deadpan voice.

Why this line survived: the brief asks for a single sentence a reader
grasps in about two seconds, built on a specific absurd grudge only
this router could plausibly hold, and it warns that shorter is
stronger. My ten drafts included a blinking SOS, fourteen devices
treated as family, a password shared with neighbours, and the router
simply needing sleep. The sleep and generic reboot ideas went first,
since they are the first thing most entrants reach for and would blur
into the pile. The winner confesses outright to cutting out at the
finale — the worst possible moment, and one the brief names — then
justifies it with a six-year grievance and one concrete, smelly
object: fish microwaved right beside the router while it took the
blame for buffering. That scene is instantly visual, the confession
is first person, and the resentment is saved for the final words,
'beside me', with no explanatory tail after them. It runs 110
characters in one sentence. The program is deterministic by design:
no network, no clock, no randomness, identical output on every run.
"""
import os

# The punch ending is "beside me" — the grudge lands in the last two words.
LINE = (
    "I cut out at the finale because for six years you've blamed me for "
    "buffering while microwaving fish beside me."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
