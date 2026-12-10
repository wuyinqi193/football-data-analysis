
def calculate_shot_accuracy(shots_on_target,total_shots):
    if total_shots==0:
        return 0
    return shots_on_target/total_shots*100

def calculate_goals_per_match(goals,matches):
    if matches==0:
        return 0
    return goals/matches