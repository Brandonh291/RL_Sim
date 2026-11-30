# Mage Class
import time

import numpy as np
from Spell_List import Mage_Spell


class Mage:
    """Acts as  Mage casting spells from a given Mage_Spell List, defined at Level 60.

        Attributes:
            hp (int): Total Number of Hitpoints of the creature targeted by the mage.
        """

    # ==========================================
    # INITIALIZATION
    # ==========================================
    def __init__(self,hp):
        # Sim Items
        self.time = 0
        self.damage = 0
        self.prev_time = 0

        # Character States
        # HP 5% Increments
        self.tar_total_hp = hp
        self.tar_cur_hp = hp
        self.hp_size = 21
        self.cur_state = (self.tar_cur_hp,)

        # Mana 5% Increments
        self.mana = 5103
        self.cur_mana = self.mana
        self.mana_size = 21

        self.GCD = 1.5
        self.cur_GCD = 0.0
        self.gcd_size = 16
        self.cur_state = (self.tar_cur_hp,self.cur_mana, int(self.cur_GCD*10))

        # Spell States
        self.spell_list = Mage_Spell.spell_list
        self.cur_state += Mage_Spell.spell_default_state

        # Build State and Action Variables
        self.action_count = Mage_Spell.action_count
        self.action_labels = Mage_Spell.action_list
        self.state_labels = ["HP", "Mana" , "GCD Timer"] + Mage_Spell.state_list

        self.state_size = (self.hp_size, self.mana_size, self.gcd_size) + Mage_Spell.state_size
        self.q_array_size = (self.hp_size, self.mana_size, self.gcd_size) + Mage_Spell.state_size + (self.action_count,)


    # ==========================================
    # GENERATE AVAILABLE ACTIONS AND PERFORM ONE
    # ==========================================
    def take_action(self, q_table, explore_prob):
        # Get current damage dealt and time taken
        self.damage = self.tar_cur_hp
        self.prev_time = self.time

        # Choose Available Actions Based on **Effects** and Mana and Cooldowns
        avail_act = ()
        for spell in range(len(self.spell_list)):
            if self.spell_list[spell]["Mana Cost"] <= self.cur_mana:
                if self.spell_list[spell]["Cooldown Remaining"]==0.0:
                    if self.spell_list[spell]["GCD?"] and self.cur_GCD == 0.0:
                        avail_act += (spell,)
                    if not self.spell_list[spell]["GCD?"]:
                        avail_act += (spell,)

        if np.random.rand() < explore_prob:
            action = np.random.choice(avail_act)
        else:
            avail = np.array(q_table[self.cur_state])[list(avail_act)]
            action = avail_act[np.argmax(avail)]

        # If the spell is on GCD then start the GCD timer
        if self.spell_list[action]["GCD?"]:
            self.cur_GCD = self.GCD

        # Perform Time Skip in accordance with ability cast time
        self.time_skip(self.spell_list[action]["Cast Time"])

        # Once cast is complete, remove mana, apply damage, and set cooldown
        # Does nothing if it is the Wait action
        if not self.spell_list[action]["Name"] == "Wait":
            self.cur_mana -= self.spell_list[action]["Mana Cost"]
            self.tar_cur_hp -= np.random.randint(self.spell_list[action]["Instant Damage Range"][0],
                                                 self.spell_list[action]["Instant Damage Range"][1])
            self.spell_list[action]["Cooldown Remaining"] = self.spell_list[action]["Cooldown"]

            # If spell is a dot affect, apply DoT timer
            if self.spell_list[action]["DoT?"]:
                self.spell_list[action]["DoT Current Time"] = self.spell_list[action]["DoT Length"]

        # Calculate Damage done during cast time
        self.damage -= self.tar_cur_hp
        self.prev_time = self.time - self.prev_time

        return action

    def get_state(self):
        # This is returning an array of the positions for each state dimension
        if self.tar_cur_hp <= 0:
            self.tar_cur_hp = 0
        if self.cur_mana <= 0:
            self.cur_mana = 0
        if self.cur_GCD <= 0.0:
            self.cur_GCD = 0.0
        self.cur_state = (int(self.tar_cur_hp / self.tar_total_hp * 100/5),
                          int(self.cur_mana / self.mana * 100/5),
                          int(self.cur_GCD *10),)
        for spell in self.spell_list:
            if spell["Has State?"]:
                self.cur_state += (spell["State Current Value"],)

        return self.cur_state

    def time_skip(self, time):
        # Set time to pass
        time_to_pass = time

        # Loop for 0.1 second increments
        while time_to_pass > 0:

            # Decrement GCD
            if self.cur_GCD > 0.0:
                self.cur_GCD -= 0.1
            else:
                self.cur_GCD = 0.0

            # Decrement DoTs and Effects
            for spell in self.spell_list:
                if spell["DoT?"]:
                    if spell["DoT Current Time"] > 0.0:
                        spell["DoT Current Time"] -= 0.1
                        if spell["DoT Current Time"] in spell["DoT Time Ticks"]:
                            pos = spell["DoT Time Ticks"].index(spell["DoT Current Time"])
                            self.tar_cur_hp -= spell["DoT Damage Ticks"][pos]
                if spell["Has State?"]:
                    if spell["DoT?"]:
                        spell["State Current Value"] = int(spell["DoT Current Time"])
                    else:
                        spell["State Current Value"] = int(spell["Cooldown Remaining"])
                if spell["Cooldown Remaining"] > 0.0:
                    spell["Cooldown Remaining"] -= 0.1

            # Increment Time
            time_to_pass -= 0.1

        self.time += time

    def calculate_reward(self):
        if self.tar_cur_hp <= 0:
            # Reward is a flat 100
            reward = 10
        else:
            # Reward is based on the time taken for the task
            # Waiting is bad, should always try to be doing something
            if self.damage > 0:
                reward = -0.1 + 0.1* (self.damage/self.tar_total_hp*100)
            else:
                reward = -0.5

        return reward

    def reset(self):
        self.tar_cur_hp = self.tar_total_hp
        self.time = 0
        self.cur_mana = self.mana
        self.cur_GCD = 0.0

        for spell in self.spell_list:
            if spell["DoT?"]:
                if spell["DoT Current Time"] > 0.0:
                    spell["DoT Current Time"] = 0.0
            if spell["Has State?"]:
                if spell["DoT?"]:
                    spell["State Current Value"] = int(spell["DoT Current Time"] / 0.1)
            if spell["Cooldown Remaining"] > 0.0:
                spell["Cooldown Remaining"] = 0.0
