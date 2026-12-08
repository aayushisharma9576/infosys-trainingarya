import copy
original_list = [1, 2, [3, 4]]
# Create a deep copy of the original list
deep_copied_list = copy.deepcopy(original_list)

#modifying the deep copied list
deep_copied_list[2][0] = 'changed'

