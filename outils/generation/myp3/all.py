"""Regenerates every MYP 3 page made by a script. Run from en/myp3/robots:  python3 ../../../outils/generation/myp3/all.py"""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
PAGES = [("c01_mission.py","01-rover-mission.html"),("c02_rules.py","02-rules-up-close.html"),("c03_macgyver.py","03-mission-macgyver.html"),
         ("c04_simulator.py","04-simulator.html"),("c05_robot.py","05-real-robot.html"),("c06_remote.py","06-remote-control-signal.html"),
         ("c07_need.py","07-need-interactors.html"),("c08_requirements.py","08-requirements.html"),("c09_useful_object.py","09-useful-object.html")]
for script, out in PAGES:
    subprocess.run([sys.executable, os.path.join(D, script), out], check=True)
subprocess.run([sys.executable, os.path.join(D, "project.py")], check=True)
print("ok")
