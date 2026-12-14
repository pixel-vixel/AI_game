import csv

def collect_data(player, enemies, action):
    if not enemies:
        return 

    file = open('game_data.csv', 'a', newline='')

    writer = csv.writer(file)

    if file.tell() == 0:
        row = ['p_x']
        for i in range(1, 6):
            row.append(f"e{i}dx")
            row.append(f"e{i}dy")
        row.append('action')
        writer.writerow(row)

    row = [player.x]
    for i in range(5):
        if i < len(enemies):
            row.append(player.x - enemies[i].x)
            row.append(player.y - enemies[i].y)
        else:
            row.append(None)
            row.append(None)
    row.append(action)

    writer.writerow(row)

    file.close()