import time

def update_rpc(state_data, rpc, display_option):
    player_system = state_data['system']
    player_hull = int(state_data['hull'])
    player_shield = state_data['shield']
    if state_data['shield'] == False:
        display_shield = "Offline"
    else:
        display_shield = "Online"
    if display_option == 0:
        rpc.set_activity(
            details=f"Shields: {display_shield}",
            state=f"Hull integrity: {player_hull}%"
        )
        display_option = 1
    else:
        if player_shield == False:
            display = f"Hull integrity: {player_hull}% (Shields: offline)"
        else:
            display = f"Shields: {display_shield}"
        rpc.set_activity(
        state=f"System: {player_system}",
        details=display
        )
        display_option = 0
    return display_option