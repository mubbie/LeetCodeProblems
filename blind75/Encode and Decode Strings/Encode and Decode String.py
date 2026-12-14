from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        special_char = "#"

        for item in strs:
            length = len(item)
            output += str(length) + special_char + item

        return output


    def decode(self, s: str) -> List[str]:
        output = []
        idx = 0
        special_char = "#"

        while idx < len(s):
            sp_char_idx = s.find(special_char, idx)
            if sp_char_idx < 0 or not s[idx:sp_char_idx].isdecimal():
                raise ValueError("Invalid length prefix")
            length = int(s[idx:sp_char_idx])
            if sp_char_idx + 1 + length > len(s):
                raise ValueError("Truncated string")
            og_string = s[sp_char_idx+1 : sp_char_idx+length+1]
            output.append(og_string)
            idx = sp_char_idx+length+1

        return output
