from copy import deepcopy

def forward_checking(assignment, variables, domains, is_valid_func, nodes_explored=0):
    if len(assignment) == len(variables):
        return assignment, nodes_explored

    unassigned = [v for v in variables if v not in assignment]
    var = min(unassigned, key=lambda v: len(domains[v]))

    for value in domains[var]:
        nodes_explored += 1
        if is_valid_func(assignment, var, value):
            assignment[var] = value
            temp_domains = deepcopy(domains)
            consistent = True
            for other_var in unassigned:
                if other_var == var:
                    continue
                temp_domains[other_var] = [v for v in temp_domains[other_var] if is_valid_func(assignment, other_var, v)]
                if not temp_domains[other_var]:
                    consistent = False
                    break
            if consistent:
                result, nodes_explored = forward_checking(assignment, variables, temp_domains, is_valid_func, nodes_explored)
                if result:
                    return result, nodes_explored
            assignment.pop(var)
    return None, nodes_explored
