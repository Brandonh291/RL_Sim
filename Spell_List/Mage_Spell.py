
wand = {
    "Name": "Wand",
    "Action":{
        "Self?" : False,
        "Mana Cost": 0.0,
        "Cast Time": 1.8,
        "Cooldown": 0.0,
        "Cooldown Remaining": 0.0,
        "Damage": [87,147],
    }
}

frostbolt = {
    "Name": "Frostbolt",
    "Action":{
        "Self?" : False,
        "Mana Cost": 290,
        "Cast Time": 3.0,
        "Cooldown": 0.0,
        "Cooldown Remaining": 0.0,
        "Damage": [470,505]
    }
}

fireball = {
    "Name": "Fireball",
    "Action":{
        "Self?" : False,
        "Mana Cost": 410,
        "Cast Time": 3.5,
        "Cooldown": 0.0,
        "Cooldown Remaining": 0.0,
        "Damage": [437,553]
    },
    "DoT":{
        "Name":"Fireball",
        "Time":12.0,
        "Max Time":12.0,
        "DoT Damage Ticks": [15,15,15,15],
        "DoT Time Ticks": [6,4,2,0]
    }
}

pyroblast = {
    "Name": "Pyroblast",
    "Action":{
        "Self?" : False,
        "Mana Cost": 440,
        "Cast Time": 6.0,
        "Cooldown": 0.0,
        "Cooldown Remaining": 0.0,
        "Damage": [547,674]
    },
    "DoT":{
        "Name":"Pyroblast",
        "Time":12.0,
        "Max Time":12.0,
        "DoT Damage Ticks": [53,53,53,53],
        "DoT Time Ticks": [9,6,3,0]
    }
}

actions = [wand, frostbolt, fireball, pyroblast]








#
# wait = {
#     "Name": "Wait",
#     "Mana Cost %": False,
#     "Mana Cost": 0,
#     "Cast Time": 0.1,
#     "GCD?": False,
#     "Cooldown": 0.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": False,
#     "Instant Damage Range": [0, 0],
#     "DoT?": False,
#     "DoT Damage Ticks": [],
#     "DoT Time Ticks": [],
#     "Affected By": [],
#     "Has State?" : False,
#     "State Name" : "",
#     "State Size" : 0,
#     "State Current Value": 0
# }
#
# frostfire_bolt = {
#     "Name": "Frostfire bolt",
#     "Mana Cost %": False,
#     "Mana Cost": 370,
#     "Cast Time": 3.0,
#     "GCD?": True,
#     "Cooldown": 0.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": True,
#     "Instant Damage Range" : [286,331],
#     "DoT?": True,
#     "DoT Length": 9.0,
#     "DoT Damage Ticks": [19,19,19],
#     "DoT Time Ticks": [6.0,3.0,0.0],
#     "DoT Current Time":0.0,
#     "Has State?" : True,
#     "State Name" : "Frostfire Bolt DoT",
#     "State Size" : 10,   # 1 Second increments
#     "State Current Value": 0
# }
#
# fireblast = {
#     "Name": "Fireblast",
#     "Mana Cost %": False,
#     "Mana Cost": 340,
#     "Cast Time": 0.0,
#     "GCD?": True,
#     "Cooldown": 8.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": True,
#     "Instant Damage Range" : [417,489],
#     "DoT?": False,
#     "DoT Length": 0.0,
#     "DoT Damage Ticks": [],
#     "DoT Time Ticks": [],
#     "DoT Current Time":0.0,
#     "Has State?" : True,
#     "State Name" : "Fireblast Cooldown",
#     "State Size" : 9,   # 1 Second increments
#     "State Current Value": 0
# }
#
# icelance = {
#     "Name": "Icelance",
#     "Mana Cost %": False,
#     "Mana Cost": 160,
#     "Cast Time": 0.0,
#     "GCD?": True,
#     "Cooldown": 8.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": True,
#     "Instant Damage Range" : [140,164],
#     "DoT?": False,
#     "DoT Length": 0.0,
#     "DoT Damage Ticks": [],
#     "DoT Time Ticks": [],
#     "DoT Current Time":0.0,
#     "Has State?" : True,
#     "State Name" : "Icelance Cooldown",
#     "State Size" : 9,   # 1 Second increments
#     "State Current Value": 0
# }
# #spell_list = [frostbolt, fireball, pyroblast, wand, wait, frostfire_bolt, fireblast, icelance]
# spell_list = [frostbolt, fireball]
#
# # Build Action list
# action_list = []
# for spell in spell_list:
#     action_list.append(spell["Name"])
# action_count = len(action_list)
#
# # Build Spell State List and Size List
# state_list = []
# state_size = ()
# spell_default_state = ()
# for spell in spell_list:
#     if spell["Has State?"]:
#         state_list.append(spell["State Name"])
#         state_size += (spell["State Size"],)
#         spell_default_state += (spell["State Current Value"],)
#
# # Build Base Q_Array size
# q_array_size = state_size + (len(action_list),)