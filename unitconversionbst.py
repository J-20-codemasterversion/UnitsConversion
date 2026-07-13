class Edge:
    def __init__(self, multipler, to_node):
        self.multipler = multipler
        self.to_node = to_node

class Node:
    def __init__(self, node):
        self.node = node
        self.edges=[]
        
    def add_edges(self, multipler, to_node):
        #add edge for each unitnode
        edge=Edge((multipler, to_node))
        self.edges.append(edge)
        
        
def parse_facts(facts):#fact(str, float, str)
      from collections import deque
def answer_query(query, facts):
    starting_amount, left_unit, right_unit= query
    if (left_unit not in facts) or (right_unit not in facts):
        return None
    visited = set()

    # Given node, we want to enqueue (current_amount, unit_to_check)
    to_visit = deque()
    to_visit.push((left_unit, starting_amount))
    visited.add(left_unit)
    while not to_visit.is_empty():
        current_unit, currrent_amount=to_visit.popleft()
        if current_unit == right_unit: return currrent_amount
        for edge in current_unit.edges:
            if edge.to_node not in visited:
                visited.add(edge.to_node)
                updated_amount = currrent_amount*edge.multipler
                to_visit.push((edge.to_node, updated_amount))

    return None
                
                
        

        

        
        
        
        