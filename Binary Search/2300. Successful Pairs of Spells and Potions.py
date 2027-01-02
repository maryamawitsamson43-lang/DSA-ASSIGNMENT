class Solution(object):
    def successfulPairs(self, spells, potions, success):
        potions.sort()
        pairs = []

        for s in spells:
            l, h = 0, len(potions) - 1

            while l <= h:
                mid = (l + h) // 2
                if potions[mid] * s >= success:
                    h = mid - 1
                else:
                    l = mid + 1

            pairs.append(len(potions) - l)

        return pairs
