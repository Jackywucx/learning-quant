players = ['charles', 'martina', 'michael', 'florence', 'eli']
#experience slicing a list

print('slices first three players:')
print(players[0:3])

print('slices the second to the last player:')
print(players[1:])

print('slices the last three platers:')
print(players[-3:])

#experience copying a list
my_players = players[:]
my_players.append('messi')
players.append('ronaldo')

print('my players list is:',my_players)
print('the original players list is:',players)
#这代表他们是独立的，不会因为一个改变另一个
