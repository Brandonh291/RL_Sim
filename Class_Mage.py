# Mage Class
import copy
import time

import numpy as np
from Spell_List import Mage_Spell


class Mage:
    # ==========================================
    # INITIALIZATION
    # ==========================================
    def __init__(self,num_enemies):
        self.max_enemies = num_enemies
        self.actions = Mage_Spell.actions
        self.reset()

    # ==========================================
    # Get State
    # ==========================================
    def get_state(self):

        # Check Self States
        self.state = []
        self.mask = []

        # Build State and Mask Lists
        for count in range(len(self.enemies)+1):
            ####################################
            # State List
            ####################################
            inner_state = []

            inner_state.append(1.0) # Bias - Same across all
            inner_state.append(self.cur_health / self.max_health) # Character HP, Same across all
            inner_state.append(self.cur_mana / self.max_mana)  # Character Mana, Same Across All

            # Target Health, Self for character, otherwise its the enemies
            if count == 0:
                inner_state.append(self.cur_health / self.max_health)
            else:
                inner_state.append(self.enemies[count-1]["HP"] / self.enemies[count-1]["Max_HP"])

            # For each Spell, if  a "DoT", "Buff", or "Debuff" exists, add to the action table
            for action in self.actions:

                # Add DoTs on enemy states
                if "DoT" in action:
                    if count > 0:
                        # If the enemy has a dot of the same name applied
                        if action["Name"] in self.enemies[count-1]:
                            #For DoT we care about % of duration left
                            inner_state.append(self.enemies[count-1][action["Name"]]["Time"]/
                                               self.enemies[count-1][action["Name"]]["Max Time"])
                        else:
                            inner_state.append(0.0)
                    else:
                        # Self doesn't care about the dura
                        inner_state.append(0.0)

                # Add general states (buffs, effects)
                # TODO

                # Add debuffs
                # TODO

            # Append State list for row
            self.state.append(inner_state)

            ####################################
            # Action List
            ####################################
            inner_mask = []
            for action in self.actions:
                # For each action we will add a column to the mask
                if "Action" in action:
                    # if its a self action, only apply to self
                    if action["Action"]["Self?"] and count == 0:
                        if action["Action"]["Mana Cost"] <= self.cur_mana:
                            if action["Action"]["Cooldown Remaining"] == 0.0:
                                inner_mask.append(True)
                            else:
                                inner_mask.append(False)
                        else:
                            inner_mask.append(False)

                    # If its not a self action, apply to enemies
                    elif not action["Action"]["Self?"] and count != 0:
                        if action["Action"]["Mana Cost"] <= self.cur_mana:
                            if action["Action"]["Cooldown Remaining"] == 0.0:
                                inner_mask.append(True)
                            else:
                                inner_mask.append(False)
                        else:
                            inner_mask.append(False)

                    # If its neither, make it a false
                    else:
                        inner_mask.append(False)
            self.mask.append(inner_mask)

        return (np.array(self.state),np.array(self.mask),)

    def take_action(self, target, action):
        #######################
        # Perform Action
        #######################
        pre_dam = self.total_damage
        pre_time = self.time
        spell = self.actions[action]
        target_name = self.enemies[target-1]["Name"]
        if target >= 1:
            # Time Skip for Cast Time, collect Damage Dealt
            self.time_skip(spell["Action"]["Cast Time"])

            # Only finishes if target still alive
            for i in range(len(self.enemies)):
                if self.enemies[i]["Name"] == target_name:
                    if self.enemies[i]["HP"] > 0:
                        # After cast is finished, deal instant damage
                        cast_damage = np.random.randint(spell["Action"]["Damage"][0],
                                                        spell["Action"]["Damage"][1])

                        self.enemies[i]["HP"] -= cast_damage
                        self.total_damage += cast_damage
                        self.cur_mana -= spell["Action"]["Mana Cost"]

                        # If DoT, apply to enemy
                        if "DoT" in spell:
                            # For DoT we care about % of duration left
                            self.apply_dot(target_name, action)


        self.check_living()
        self.reward, self.done = self.calculate_reward(pre_dam, pre_time)
        self.next_state, self.next_mask = self.get_state()

        return self.next_state, self.next_mask, self.reward, self.done

    def remove_dot(self, target, name):
        self.enemies[target-1].pop(name)
        #print("Removed DoT",name)

    def apply_dot(self, target, action):
        name = self.actions[action]["DoT"]["Name"]
        print("target name",target)
        print(name)
        print(self.actions[action]["DoT"])
        for i in range(len(self.enemies)):
            if self.enemies[i]["Name"] == target:
                # If dot is not in the enemy then apply it, otherwise refresh cooldown
                if not name in self.enemies[i]:
                    self.enemies[i][name] = copy.deepcopy(self.actions[action]["DoT"])
                else:
                    self.enemies[i][name]["Time"] =  self.enemies[i][name]["Max Time"]
                print(self.enemies[i][name])


    def time_skip(self, cast_time):
        time_wait = cast_time
        while time_wait > 0:
            # Do all other DoT Damage effects
            for count in range(len(self.enemies)+1):
                if count == 0:
                    # Reduce self counts
                    continue
                else:
                    for dot in self.actions:
                        # Check if a DoT spell exists in the enemy dict
                        if dot["Name"] in self.enemies[count-1]:
                            # Decrease timer of existing DoT
                            self.enemies[count-1][dot["Name"]]["Time"] -= 0.1
                            if self.enemies[count - 1][dot["Name"]]["Time"] <= 0:
                                self.enemies[count - 1][dot["Name"]]["Time"] = 0

                            # Apply Damage if applicable by checking if the time is in the time tick list
                            if self.enemies[count-1][dot["Name"]]["Time"] in self.enemies[count-1][dot["Name"]]["DoT Time Ticks"]:
                                pos = self.enemies[count-1][dot["Name"]]["DoT Time Ticks"].index(self.enemies[count-1][dot["Name"]]["Time"])
                                damage = self.enemies[count-1][dot["Name"]]["DoT Damage Ticks"][pos]
                                self.enemies[count-1]["HP"] -= damage
                                self.total_damage += damage

                            # If time is zero, remove from list
                            if self.enemies[count-1][dot["Name"]]["Time"] <= 0:
                                self.remove_dot(count, dot["Name"])

            self.check_living()
            print(self.enemies)
            time_wait -= 0.1
            self.time += 0.1

    def check_living(self):
        while True:
            finished = True
            if len(self.enemies) == 0:
                break
            for count in range(len(self.enemies)):
                if self.enemies[count]["HP"] <= 0:
                    self.enemies.pop(count)
                    self.killed += 1
                    finished = False
                    break
            if finished:
                break

    def calculate_reward(self,pre_dam, pre_time):
        reward = (self.total_damage-pre_dam) / (self.time-pre_time) / self.total_health

        done = False
        if self.killed == self.max_enemies:
            done = True
            reward += 10
        reward -= 0.1

        return reward, done

    def reset(self):
        self.cur_health, self.max_health = 10000, 10000
        self.cur_mana, self.max_mana = 10000, 10000
        self.time = 0.0
        self.dps = 0.0
        self.damage = 0.0
        self.killed = 0
        self.total_damage = 0.0
        self.total_health = 10000*self.max_enemies
        # Create enemies
        self.enemies = []
        for i in range(self.max_enemies):
            hp = 10000
            self.enemies.append({
                "Name":f"Enemy {i}",
                "HP":hp,
                "Max_HP":hp,
                "Dead":False
            })
            #print(self.enemies)
        return self.get_state()
