import datetime
diary = {'понедельник': {
    'утро': ['погулять с собакой'],
    'день': [],
    'вечер': ['погулять с собакой']
},
'вторник': {
    'утро': ['погулять с собакой'],
    'день': [],
    'вечер': ['погулять с собакой']
},
'среда': {
    'утро': ['погулять с собакой'],
    'день': [],
    'вечер': ['погулять с собакой']
},
'четверг': {
    'утро': ['погулять с собакой'],
    'день': [],
    'вечер': ['погулять с собакой']
},
'пятница': {
    'утро': ['заехать в шиномонтаж', 'помыть машину'],
    'день': [],
    'вечер': ['поход в театр', 'ужин в кафе']
},
'суббота': {
    'утро': [],
    'день': [],
    'вечер': []
},
'воскресенье': {
    'утро': [],
    'день': [],
    'вечер': []
}}
#1
print("#1")
diary.pop('суббота', None)
diary.pop('воскресенье', None)

diary[('суббота','воскресенье')]=['Посадить цветы']
try:
    diary[['суббота','воскресенье']]=['Посадить цветы']
except:
    print('Нельзя сделать ключ суббота,воскресенье списком')

#2
print("#2")
diary['вторник']['утро'].append('Поход к зубному')
print(diary['вторник']['утро'])

#3
print("#3")
newls=[]
for i in diary['пятница']['вечер']:
    if i=='поход в театр':
        newls.append('поход в кино')
    else:
        newls.append(i)
diary['пятница']['вечер']=newls
print(diary['пятница']['вечер'])

#4
print("#4")
for i in diary['четверг']:
    if 'погулять с собакой' in diary['четверг'][i]:
        diary['четверг'][i].remove('погулять с собакой')
print(diary['четверг'])

#5
print("#5")
print(diary['пятница']['утро'][1])

#6
print("#6")
diary.pop('понедельник', None)

try:
    print(diary['понедельник'])
except:
    print('Нельзя вызывать день которого нет')
#a=[1,2]

#7
print("#7")
def give_me_work_on_the_day(day):
    if type(day)==str:
        try:
            for i in diary[day]:
                #st=*diary[day][i]
                print(i,":",*diary[day][i])
        except:
            print(f'Дня недели {day} не существует')

    elif type(day==int):
        weekdays=['понедельник','вторник','среда','четверг','пятница','суббота','воскресенье']
        try:
            
            for i in diary[weekdays[day]]:
                #st=*diary[day][i]
                print(i,":",*diary[weekdays[day]][i])
        except:
            print(f'Дня недели с индексом {day} не существует')
    else:
        print('Нееее')

give_me_work_on_the_day('вторник')
give_me_work_on_the_day('повторник')

#8
print("#8")
give_me_work_on_the_day(datetime.datetime.now().weekday())

#9
print("#9")
def drop_scedule():
    for i in diary:
        for j in diary[i]:
            if type(diary[i])!=list:
                
                
                diary[i][j]=[]
                
            else:
                diary[i]=[]


drop_scedule()
print(diary)

#10
print('#10')
def add_work():

    while True:
        print('Введите день недели')
        day=input()
        print("Введите время суток")
        time=input()
        print('Введите задачу')
        work=input()
        try:
            try: 
                diary[day][time].append(work)
                break
            except:
                pass
        except:
            pass
add_work()
add_work()
#print(diary)

give_me_work_on_the_day('вторник')