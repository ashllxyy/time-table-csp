from copy import deepcopy

def select_variable(assignment, variables, domains):
    unassigned = [v for v in variables if v not in assignment]
    return min(unassigned, key=lambda var: len(domains[var])) if unassigned else None

def order_values(var, assignment, domains, variables):
    def count_constraints(value):
        count = 0
        for other_var in variables:
            if other_var not in assignment and value in domains[other_var]:
                count += 1
        return count
    return sorted(domains[var], key=count_constraints)

def backtracking(assignment, variables, domains, is_valid_func, nodes_explored=0):
    if len(assignment) == len(variables):
        return assignment, nodes_explored
    var = select_variable(assignment, variables, domains)
    for value in order_values(var, assignment, domains, variables):
        nodes_explored += 1
        if is_valid_func(assignment, var, value):
            assignment[var] = value
            result, nodes_explored = backtracking(assignment, variables, domains, is_valid_func, nodes_explored)
            if result:
                return result, nodes_explored
            assignment.pop(var)
    return None, nodes_explored