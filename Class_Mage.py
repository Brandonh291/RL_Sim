# Mage Class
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

    def get_state(self):

        # Check Self States
        self.state = []
        self.mask = []

        for count in range(len(self.enemies)+1):
            inner_state = []


            inner_state.append(1.0) # Bias - Same across all
            inner_state.append(self.cur_health / self.max_health) # Character HP, Same across all
            inner_state.append(self.cur_mana / self.max_mana)  # Character Mana, Same Across All

            # Target Health, Self for character, otherwise its the enemies
            if count == 0:
                inner_state.append(self.cur_health / self.max_health)
            else:
                inner_state.append(self.enemies[count-1]["HP"] / self.enemies[count-1]["Max_HP"])

            for action in self.actions:
                inner_state.append(action[""])
                if action["Cooldown"] != 0.0:
            # Actions as a loop, Apply Cooldown for all as a percentage if a cooldown exists, not the current val
            inner_state.append()

        inner_state = [
            1.0,
            self.cur_health / self.max_health,  # Self Hp
            self.cur_mana / self.max_mana,  # Self mana
            self.cur_health / self.max_health  # Self Hp
        ]
        for action in self.actions:
            if action["Cooldown"] != 0.0:
                # If it has a cooldown, add as a state of a percentage remaining
                inner_state.append(action["Cooldown Remaining"]/action["Cooldown"])
            # If DoT is self applied, add here, else its a 0.0
            if action["DoT?"] and action["Self?"]:
                inner_state.append(action["DoT Current Time"]/action["DoT Full Time"])
            else:
                inner_state.append(0.0)


        # Check Self useable Actions

        inner_mask = []
        for action in self.actions:
            if action["Self?"]:
                if action["Mana Cost"] <= self.cur_mana:
                    if action["Cooldown Remaining"] == 0.0:
                        inner_mask.append(True)
                    else:
                        inner_mask.append(False)
                else:
                    inner_mask.append(False)
            else:
                inner_mask.append(False)


        # Create self state and mask
        self.state.append(inner_state)
        self.mask.append(inner_mask)

       # Create enemy state and mask
        for i in range(self.max_enemies):
            # Create Enemy State
            inner_state = [
                1.0,
                self.cur_health / self.max_health,  # Self Hp
                self.cur_mana / self.max_mana,  # Self mana
                self.enemies[i]["HP"]/self.enemies[i]["Max_HP"]
            ]
            for action in self.actions:
                if action["Cooldown"] != 0.0:
                    # If it has a cooldown, add as a state of a percentage remaining
                    inner_state.append(action["Cooldown Remaining"] / action["Cooldown"])
                # If DoT is self applied, add here, else its a 0.0
                if action["DoT?"] and not action["Self?"]:
                    # Put a DoT State for Each Enemy
                    for count in range(len(self.enemies)):
                        inner_state.append(action["DoT Current Time"] / action["DoT Full Time"])
                else:
                    inner_state.append(0.0)

            # Check Enemy Targetable Actions
            inner_mask = []
            for action in self.actions:
                if self.enemies[i]["HP"] > 0:
                    if not action["Self?"]:
                        if action["Mana Cost"] <= self.cur_mana:
                            if action["Cooldown Remaining"] == 0.0:
                                inner_mask.append(True)
                            else:
                                inner_mask.append(False)
                        else:
                            inner_mask.append(False)
                    else:
                        inner_mask.append(False)
                else:
                    inner_mask.append(False)

            # Create self state and mask
            self.state.append(inner_state)
            self.mask.append(inner_mask)

        return (np.array(self.state),
                np.array(self.mask),
                )

    def take_action(self, target, action):
        #######################
        # Perform Action
        #######################
        pre_dam = self.total_damage
        pre_time = self.time
        if target >= 1:
            # Time Skip for Cast Time, collect Damage Dealt
            self.time_skip(self.actions[action])

            # Only finishes if target still alive
            if self.enemies[target - 1]["HP"] > 0:
                # After cast is finished, deal instant damage
                cast_damage = np.random.randint(self.actions[action]["Damage"][0], self.actions[action]["Damage"][1])

                self.enemies[target - 1]["HP"] -= cast_damage
                self.total_damage += cast_damage
                self.cur_mana -= self.actions[action]["Mana Cost"]

        self.reward, self.done = self.calculate_reward(pre_dam, pre_time)

        self.next_state, self.next_mask = self.get_state()

        return self.next_state, self.next_mask, self.reward, self.done

    def time_skip(self, action):
        time_wait = action["Cast Time"]

        while time_wait > 0:
            # Do all other DoT Damage effects
            for action in self.actions:
                if action["Cooldown Remaining"] > 0:
                    if action["Self?"]:
                        action["Cooldown Remaining"] -= 0.1
                    else:
                        action["Cooldown Remaining"] -= 0.1
                        if action["Cooldown Remaining"] in action["DoT Time Ticks"]:
                            pos = action["DoT Time Ticks"].index(action["Cooldown Remaining"])
                            self.

            time_wait -= 0.1


    def calculate_reward(self,pre_dam, pre_time):
        reward = (self.total_damage-pre_dam) / (self.time-pre_time)
        done = False
        for i in range(self.max_enemies):
            if self.enemies[i]["HP"] <= 0:
                self.killed += 1
        if self.killed == self.max_enemies:
            done = True
            reward += 10

        return reward, done

    def reset(self):
        self.cur_health, self.max_health = 10000, 10000
        self.cur_mana, self.max_mana = 10000, 10000
        self.time = 0.0
        self.dps = 0.0
        self.damage = 0.0
        self.killed = 0
        self.total_damage = 0.0
        # Create enemies
        self.enemies = []
        for i in range(self.max_enemies):
            hp = 10000
            self.enemies.append({
                "HP":hp,
                "Max_HP":hp,
                "Dead":False
            })
        return self.get_state()
