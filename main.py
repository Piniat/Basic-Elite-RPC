from modules import get_journal_file, rpc_update
import json
import time
import discordrpc
import os 
import sys

#Journal folder path (Will add config file to store instead of hardcoding later)
journal_path = ""

#get the latest journal file on launch
journal_file = get_journal_file.get_latest_journal(journal_path, "")

#Switches rpc display
display_option = 0

discord_appid = 000000

#stops the app from sleeping on first read
launch = True

state_data = {
    'system': "Unknown System",
    'hull': 100,
    'shield': True
}

input("Launch the game, then press enter to launch")

rpc = discordrpc.RPC(app_id=discord_appid)
rpc.set_activity(
      state="Waiting for Elite Dangerous"
)


def main_fun(rpc, journal_path, state_data):
    global journal_file
    global display_option
    global launch
    initial_read_complete = False

    while True:
        try:
            with open(journal_file, "r") as journal_read:
                if not initial_read_complete:
                    journal_read.seek(0, os.SEEK_SET) 
                    print("Performing initial full journal read...")
                else:
                    journal_read.seek(0, os.SEEK_END) 
                
                while True:
                    old_journal = journal_file
                    journal_file = get_journal_file.get_latest_journal(journal_path, journal_file)
                    if old_journal != journal_file:
                        print("New journal file found. Switching...")
                        break 
                    line = journal_read.readline() 
                    if line:
                        try:
                            event = json.loads(line.strip())
                        except json.JSONDecodeError:
                            print(f"Skipping malformed line.")
                            continue
                        if event.get('event') in ["Location", "ApproachBody", "FSDJump", "LeaveBody", "Liftoff"]:
                            if (event.get('StarSystem') != state_data['system']) and (event.get('StarSystem') != None):
                                state_data['system'] = event.get('StarSystem')
                                rpc_update.update_rpc(state_data, rpc, display_option)
                        elif event.get('event') == "HullDamage":
                            state_data['hull'] = event.get('Health') * 100
                            rpc_update.update_rpc(state_data, rpc, display_option)
                        elif event.get('event') == "Loadout":
                            state_data['hull'] = event.get("HullHealth") * 100
                            rpc_update.update_rpc(state_data, rpc, display_option)
                        elif event.get('event') == "ShieldState":
                            state_data['shield'] = event.get("ShieldsUp")
                            rpc_update.update_rpc(state_data, rpc, display_option)
                            
                        elif event.get('event') == "Shutdown":
                            print("Game closed. Terminating...")
                            time.sleep(2)
                            sys.exit(0)
                    else:
                        if not initial_read_complete:
                            initial_read_complete = True
                            print("Initial read complete. Now tailing new events.")
                        time.sleep(0.1)
                        if not launch:
                            display_option = rpc_update.update_rpc(state_data, rpc, display_option)
                            time.sleep(5)
        except Exception as e:
            print(f"Error accessing file {journal_file}: {e}. Retrying in 5 seconds.")
            time.sleep(5)

main_fun(rpc, journal_path, state_data)