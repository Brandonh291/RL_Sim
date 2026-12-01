# Mage Class
import time

import numpy as np
from Spell_List import Mage_Spell


class Mage:
    # ==========================================
    # INITIALIZATION
    # ==========================================
    def __init__(self,hp):
        self.action_list = Mage_Spell.action_list
        self.spell_list = Mage_Spell.spell_list
        self.n_actions = len(self.action_list)
        self.state_list = Mage_Spell.state_list

        # States
        # Health
        self.max_health = 10000
        self.cur_health = 10000
        # Mana
        self.max_mana = 10000
        self.cur_mana = 10000

        # Current state
        self.state = np.array([1.0, self.cur_health/self.max_health, self.cur_mana/self.max_mana])

        # DPS Variables
        self.time = 0
        self.damage = 0
        self.dps = 0
        self.prev_time = 0

    def get_state(self):
        # Append Bias
        self.state = np.array([1.0])

        # Append Health Normalize as a decimal 0 - 1.0 for 0% to 100%
        self.state = np.append(self.state, self.cur_health/self.max_health)

        # Append Mana ...
        self.state = np.append(self.state, self.cur_mana/self.max_mana)

        # Append Spells
        # TODO

        return self.state

    def take_action(self, state, explore_prob, W):
        #######################
        # Get Valid Actions
        #######################
        valid_actions = np.array([],dtype=int)
        for action in range(self.n_actions):
            if self.spell_list[action]["Mana Cost"] < self.cur_mana:
                valid_actions = np.append(valid_actions, action)

        #######################
        # Explore Random Actions
        #######################
        if np.random.rand() < explore_prob:
            action = np.random.choice(valid_actions)

        #######################
        # Get Best Valid Action
        #######################
        q_values = state @ W
        masked_q_values = np.full(self.n_actions, -np.inf)
        masked_q_values[valid_actions] = q_values[valid_actions]
        action = int(np.argmax(masked_q_values))

        #######################
        # Perform Action
        #######################
        # Perform Time Skip in accordance with ability cast time
        self.prev_time = self.time
        cur_health = self.cur_health
        self.damage = 0.0
        self.time_skip(self.spell_list[action]["Cast Time"])

        # Once cast is complete, remove mana, apply damage, and set cooldown
        # Does nothing if it is the Wait action
        if not self.spell_list[action]["Name"] == "Wait":
            self.cur_mana -= self.spell_list[action]["Mana Cost"]
            self.cur_health -= np.random.randint(self.spell_list[action]["Instant Damage Range"][0],
                                                 self.spell_list[action]["Instant Damage Range"][1])
            self.spell_list[action]["Cooldown Remaining"] = self.spell_list[action]["Cooldown"]

            # If spell is a dot affect, apply DoT timer
            if self.spell_list[action]["DoT?"]:
                self.spell_list[action]["DoT Current Time"] = self.spell_list[action]["DoT Length"]

        # Calculate Damage done during cast time
        self.damage =  self.max_health - self.cur_health
        #print("Damage", self.damage)
        self.prev_time = self.time
        self.dps = self.damage / self.prev_time
        #print("Dps: ", self.dps)
        return action

    def time_skip(self, time):
        # Set time to pass
        time_to_pass = time

        # Loop for 0.1 second increments
        while time_to_pass > 0:
            # Decrement DoTs and Effects
            for spell in self.spell_list:
                if spell["DoT?"]:
                    if spell["DoT Current Time"] > 0.0:
                        spell["DoT Current Time"] -= 0.1
                        if spell["DoT Current Time"] in spell["DoT Time Ticks"]:
                            pos = spell["DoT Time Ticks"].index(spell["DoT Current Time"])
                            self.cur_health -= spell["DoT Damage Ticks"][pos]
                if spell["Has State?"]:
                    if spell["DoT?"]:
                        spell["State Current Value"] = int(spell["DoT Current Time"])
                    else:
                        spell["State Current Value"] = int(spell["Cooldown Remaining"])
                if spell["Cooldown Remaining"] > 0.0:
                    spell["Cooldown Remaining"] -= 0.1
            time_to_pass -= 0.1
        self.time += time

    def calculate_reward(self):
        if self.cur_health <= 0:
            reward = 10
        else:
            reward = -0.1 + self.dps/self.max_health

        return reward

    def reset(self):
        self.cur_health = self.max_health
        self.time = 0
        self.cur_mana = self.max_mana

        for spell in self.spell_list:
            if spell["DoT?"]:
                if spell["DoT Current Time"] > 0.0:
                    spell["DoT Current Time"] = 0.0
            if spell["Has State?"]:
                if spell["DoT?"]:
                    spell["State Current Value"] = int(spell["DoT Current Time"] / 0.1)
            if spell["Cooldown Remaining"] > 0.0:
                spell["Cooldown Remaining"] = 0.0