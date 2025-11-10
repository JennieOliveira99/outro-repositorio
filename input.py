nome = input('Digite o nome do seu personagem:')
print('Ok' ,nome, 'vamos começar sua jornada.')

idade = int(input('Digite sua idade:'))
print('Wow que novo!\n', idade, 'anos é muito para esse rostinho juvenil.')

gold = float(input('Você está aqui por que gostaria de comprar minhas poções de stamina certo?\n Quanto você possui no seu bolso?'))
print('Poxa {0} {1} é muito pouco.'.format(nome, gold))

moregold = idade + gold
print('Como sou boazinha vou te dar o equivalente a sua idade como desconto!\n Então considere que tem na sua carteira ', moregold)

