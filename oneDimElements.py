# 1D Stiffness only
import numpy as np
from collections import defaultdict, OrderedDict

# Notes:
'''
- Does it account for non-sequential ordered nodes?

'''
# Prompt user for how many elements and nodes.
def ele_load():
    while True:
        ele_count = input("How many elements?: ").strip() # Account for white space.
        node_count = input("How many nodes?: ").strip()
        try:
            ele_count = int(ele_count)
            node_count = int(node_count)
            if ele_count <= 0 or node_count <= 0: # Check if valid numerical inputs
                print("Element count or Node count must be a positive integer. Fucking idiot.")
                continue
            return ele_count,node_count # Return the count
        
        except ValueError: # Account for non-numerical inputs
            print("Please enter a valid integer.")


def ele_stiff(ele_count):
    # Declare empty dictionary
    ele_stiff = OrderedDict()
    # Retrieve stiffness constants
    for i in range(ele_count):
        stiff = input(f"Please enter stiffness for element {i+1}: ").strip()
        ele_stiff[i+1] = int(stiff)
    
    return ele_stiff # return dictionary


def ele_nodes(ele_count):
    # Dictionary to store nodes to respective elements
    ele_local = OrderedDict()
    for i in range(ele_count):
        while True:
            n1, n2 = input(f"For element {i+1}, which two nodes does it involve? (e.g. 1 3): ").split()

            try:
                n1 = int(n1)
                n2 = int(n2)
                if(n1 <=0 or n2 <= 0): # Account for invalid numerical values
                    print("Nodes must be a positive integer. Fucking idiot.")
                    continue
                # Store nodal information
                ele_local[i+1] = (n1,n2)
                break
            except ValueError: # Account for non-numerical values
                print("Please enter a valid integer.")
    return ele_local # return dictionary


def global_stiff(node_count, ele_stiff_dict, ele_nodes_dict):
    K = np.zeros((node_count, node_count), dtype=float)

    for e in ele_nodes_dict:  # e = element id (1..ele_count)
        k = float(ele_stiff_dict[e])
        n1, n2 = ele_nodes_dict[e]

        i = n1 - 1  # 0-based index
        j = n2 - 1

        if not (0 <= i < node_count and 0 <= j < node_count):
            raise ValueError(f"Element {e} references node out of range: ({n1}, {n2})")

        # scatter-add local stiffness
        K[i, i] += k
        K[i, j] += -k
        K[j, i] += -k
        K[j, j] += k

    return K


# Final pipeline
def ele_pipeline():
    ele_count, node_count = ele_load()
    k_dict = ele_stiff(ele_count)
    n_dict = ele_nodes(ele_count)

    K    = global_stiff(node_count, k_dict, n_dict)
    print(K)

ele_pipeline()