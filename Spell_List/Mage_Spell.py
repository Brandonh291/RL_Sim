
wand = {
    "Name": "Wand",
    "Mana Cost": 0.0,
    "Cast Time": 1.8,
    "Cooldown": 0.0,
    "Cooldown Remaining": 0.0,
    "Damage": [50,100],
    "Self?" : False,
    "DoT?" : False,
    "DoT Full Time" : 0.0,
    "DoT Current Time" : 0.0,
    "DoT Damage Ticks" : [],
    "DoT Time Ticks" : []
}

frostbolt = {
    "Name": "Frostbolt",
    "Mana Cost": 0.0,
    "Cast Time": 1.8,
    "Cooldown": 0.0,
    "Cooldown Remaining": 0.0,
    "Damage": [50,100],
    "Self?" : False,
    "DoT?" : False,
    "DoT Full Time" : 0.0,
    "DoT Current Time" : 0.0,
    "DoT Damage Ticks" : [],
    "DoT Time Ticks" : []
}

actions = [wand]





#
#
# # This will contain every single spell with some set data that is standard to them.
# frostbolt = {
#     "Name": "Frostbolt",
#     "Mana Cost %": False,
#     "Mana Cost": 290,
#     "Cast Time": 3.0,
#     "GCD?": True,
#     "Cooldown": 0.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": True,
#     "Instant Damage Range" : [470,505],
#     "DoT?": False,
#     "DoT Length": 0.0,
#     "DoT Damage Ticks": [],
#     "DoT Time Ticks": [],
#     "Has State?" : False,
#     "State Name" : "",
#     "State Size" : 0,
#     "State Current Value": 0
# }
#
# pyroblast = {
#     "Name": "Pyroblast",
#     "Mana Cost %": False,
#     "Mana Cost": 440,
#     "Cast Time": 6.0,
#     "GCD?": True,
#     "Cooldown": 0.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": True,
#     "Instant Damage Range" : [547,674],
#     "DoT?": True,
#     "DoT Length": 12.0,
#     "DoT Damage Ticks": [53,53,53,53],
#     "DoT Time Ticks": [9,6,3,0],
#     "DoT Current Time":0.0,
#     "Has State?" : True,
#     "State Name" : "Pyroblast DoT",
#     "State Size" : 13, # 1 second increments
#     "State Current Value": 0
# }
#
# fireball = {
#     "Name": "Fireball",
#     "Mana Cost %": False,
#     "Mana Cost": 410,
#     "Cast Time": 3.5,
#     "GCD?": True,
#     "Cooldown": 0.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": True,
#     "Instant Damage Range" : [437,553],
#     "DoT?": True,
#     "DoT Length": 8.0,
#     "DoT Damage Ticks": [15,15,15,15],
#     "DoT Time Ticks": [6,4,2,0],
#     "DoT Current Time":0.0,
#     "Has State?" : True,
#     "State Name" : "Fireball DoT",
#     "State Size" : 9, # 1 second increments
#     "State Current Value": 0
# }
#
#
# wand = {
#     "Name": "Wand",
#     "Mana Cost %": False,
#     "Mana Cost": 0,
#     "Cast Time": 1.8,
#     "GCD?": True,
#     "Cooldown": 0.0,
#     "Cooldown Remaining": 0.0,
#     "Resets 5-Second Regen?": False,
#     "Instant Damage Range": [87, 147],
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