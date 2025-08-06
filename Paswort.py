import random



def Randome(longe, pasword):
    paswort = ''
    for i in range(longe):
        paswort += random.choice(pasword)
    return paswort

number = '1 2 3 4 5 6 7 8 9 0'.split()
bukvi = 'q w e r t y u i o p a s d f g h j k l z x c v b n m'.split()
spech = '! % & * + - ? < > ; : ~ ='.split()
paswor = number + bukvi + spech

play = 'д'

while play == 'да' or play == 'д':
    long = int(input('Длина пароля:'))
    Pasword = Randome(long, paswor)
    print('Пароль по запросу:  ',Pasword)
    print('''

    ''')
    print('Нужен ли еще пароль (да / нет)',end=' ')
    play = input().lower()
