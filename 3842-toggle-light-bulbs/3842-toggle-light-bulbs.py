class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on_bulbs = set()
        for bulb in bulbs:
            if bulb in on_bulbs:
                on_bulbs.remove(bulb)
            else:
                on_bulbs.add(bulb)
        return sorted(on_bulbs)



# class Solution:
#     def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
#         state = [False] * 101
#         for bulb in bulbs:
#             state[bulb] = not state[bulb]
#         return [i for i in range(1, 101) if state[i]]