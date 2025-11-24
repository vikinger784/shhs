#!/usr/bin/env python3

def tally(rows):
    stats = {}

    for row in rows:
        team1, team2, result = row.split(';')

        for team in (team1, team2):
            if team not in stats:
                stats[team] = [0, 0, 0, 0, 0]

        stats[team1][0] += 1
        stats[team2][0] += 1

        if result == 'win':
            stats[team1][1] += 1
            stats[team1][4] += 3
            stats[team2][3] += 1
        
        elif result == 'loss':
            stats[team2][1] += 1
            stats[team2][4] += 3
            stats[team1][3] += 1

        else:
            stats[team1][2] += 1
            stats[team2][2] += 1
            stats[team1][4] += 1
            stats[team2][4] += 1 

    sorted_teams = sorted(
        stats.items(),
        key=lambda item: (-item[1][4], item[0])
    )
    output = []
    output.append('Team                           | MP |  W |  D |  L |  P')
    for team, (MP, W, D, L, P) in sorted_teams:
        name = team[:30]
        line = f'{name:30} | {MP:2} | {W:2} | {D:2} | {L:2} | {P:2}'
        output.append(line)

    return output
