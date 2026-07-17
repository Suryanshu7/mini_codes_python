# filter ( function , sequence)
from typing import Tuple, List

seq = [1,2,3,4]
odd = lambda x: True if x % 2 != 0 else False
filtered_output =filter(odd, seq)# l=filter(lambda x: True if x % 2 != 0 else False,seq) this is same as odd variable
print(list(filtered_output))


seq_2 = [1,2,3,4,5]
mapped_output = map(lambda x: True if x % 2 != 0 else False, seq_2)
mapped_output_1 =( lambda x : x** 2 , seq)
print(f" this is the output {list(mapped_output_1)}")
print(list(mapped_output))