# Mage Class
import numpy as np
from Spell_List import Mage_Spell


class Mage:
    def __init__(self,hp):
        # Sim Items
        self.time = 0
        self.damage = 0
        self.prev_time = 0

        # Character States
        # Health
        self.tar_total_hp = hp
        self.tar_cur_hp = hp
        self.hp_size = 101
        self.cur_state = (self.tar_cur_hp,)

        # Mana
        self.mana = 5103
        self.cur_mana = self.mana
        self.mana_size = 101

        self.cur_state = (self.tar_cur_hp,self.cur_mana)


        # Spell States
        self.spell_list = Mage_Spell.spell_list
        self.cur_state += Mage_Spell.spell_default_state
        # Dot is based on the 8-second cooldown include 0.0 with 0.1 second increments
        self.fireball_dot_size = Mage_Spell.fireball["State Size"]
        self.tar_fireball_time = Mage_Spell.fireball["DoT Current Time"]

        # Dot based on 12 second cooldown 3 second proc
        self.pyroblast_dot_size = Mage_Spell.pyroblast["State Size"]
        self.tar_pyroblast_time = Mage_Spell.pyroblast["DoT Current Time"]

        # Build State and Action Variables
        self.action_count = Mage_Spell.action_count
        self.action_labels = Mage_Spell.action_list
        self.state_labels = Mage_Spell.state_list

        self.state_size = (self.hp_size, self.mana_size) + Mage_Spell.state_size
        self.q_array_size = (self.hp_size, self.mana_size) + Mage_Spell.state_size + (self.action_count,)

    def get_action(self, q_table, explore_prob):
        avail_act = ()

        for spell in range(len(self.spell_list)):
            if self.spell_list[spell]["Mana Cost"] <= self.cur_mana:
                avail_act += (spell,)
                #avail_act.append(spell)

        if np.random.rand() < explore_prob:
            action = np.random.choice(avail_act)
        else:
            # Grab from the list of Q_tables in accordance with available actions
            avail = np.array(q_table[self.cur_state])
            avail = avail[list(avail_act)]
            action = np.argmax(avail)
            action = avail_act[action]

        return action


    def take_action(self, action):
        self.damage = self.tar_cur_hp
        self.prev_time = self.time

        self.time_skip(self.spell_list[action]["Cast Time"])
        self.cur_mana -= self.spell_list[action]["Mana Cost"]

        self.tar_cur_hp -= np.random.randint(self.spell_list[action]["Instant Damage Range"][0],
                                             self.spell_list[action]["Instant Damage Range"][1])
        if self.spell_list[action]["DoT?"]:
            self.spell_list[action]["DoT Current Time"] = self.spell_list[action]["DoT Length"]

        self.damage -= self.tar_cur_hp
        self.prev_time = self.time - self.prev_time

    def get_state(self):
        # This is returning an array of the positions for each state dimension
        if self.tar_cur_hp <= 0:
            self.tar_cur_hp = 0
        if self.cur_mana <= 0:
            self.cur_mana = 0
        self.cur_state = (int(self.tar_cur_hp / self.tar_total_hp * 100),int(self.cur_mana / self.mana * 100),)
        for spell in self.spell_list:
            if spell["Has State?"]:
                self.cur_state += (spell["State Current Value"],)

        #self.curState +=  int(self.tar_fireball_time / 0.1), int(self.tar_pyroblast_time / 0.1))

        return self.cur_state

    def time_skip(self, time):
        time_to_pass = time
        while time_to_pass > 0:
            for spell in self.spell_list:
                if spell["DoT?"]:
                    if spell["DoT Current Time"] > 0.0:
                        spell["DoT Current Time"] -= 0.1
                        if spell["DoT Current Time"] in spell["DoT Time Ticks"]:
                            pos = spell["DoT Time Ticks"].index(spell["DoT Current Time"])
                            self.tar_cur_hp -= spell["DoT Damage Ticks"][pos]
                if spell["Has State?"]:
                    if spell["DoT?"]:
                        spell["State Current Value"] = int(spell["DoT Current Time"]/0.1)
            time_to_pass -= 0.1
        self.time += time

    def calculate_reward(self):
        if self.tar_cur_hp <= 0:
            # Reward is a flat 100
            reward = 10
        else:
            # Reward is based on the time taken for the task
            reward = -0.1 + 0.05* (self.damage/self.tar_total_hp*100)

        return reward

    def reset(self):
        self.tar_cur_hp = self.tar_total_hp
        self.tar_fireball_time = 0
        self.time = 0
        self.cur_mana = self.mana