from diana import Diana
from azamat import Azamat
from ainur import Ainur
import pandas as pd

def datecheck(date):
    if not date.find('-')==4 or not date.rfind('-')==7:
        print('Ошибка формата')
        return False
    if not 0<int(date[date.find('-')+1:date.rfind('-')])<13:
        print('Неверно введён месяц')
        return False
    if not 0<int(date[date.rfind('-')+1:])<32:
        print('Неверно введён день')
        return False
    return True
def wellcheck(well):
    if well in C.keys():
        return True
    else:
        return False

F=pd.read_csv("seed.csv")
C={}
class User(Diana,Azamat,Ainur):
    def __init__(self,reports):
        self.reports=reports

for s in F.values:
    if s[0] in C.keys():
        C[s[0]].reports.append((s[1],s[2]))
    else:
        C[s[0]]=User([(s[1],s[2])])
    print(s)

while True:
    print('Введите номер нужной функции 1-12:',
'0. Закрыть приложение',
'**Суточный рапорт**',
'1. Исправить добычу в рапорте после проверки значения.',
'2. Определить по значению добычи, был ли зафиксирован ноль.',
'**Журнал добычи**',
'3. Добавить рапорт с проверкой уникальности пары скважина и дата.',
'4. Найти рапорт по скважине и дате.',
'5. Удалить выбранный рапорт после подтверждения.',
'6. Выбрать рапорты за интервал включая границы и отсортировать их по дате.',
'7. Посчитать суммарную добычу и количество рапортов по каждой скважине за период.',
'8. Найти пропущенные даты по каждой скважине за период.',
'9. Определить всех лидеров по добыче за период.',
'10. Выделить непрерывные интервалы дней с нулевой добычей у выбранной скважины; отсутствие рапорта прерывает интервал.',
'11. Сравнить среднесуточную добычу двух скважин по датам, за которые есть оба рапорта.',
'12. Построить календарь по фонду за период: дата, сумма по поступившим рапортам и число отчитавшихся скважин.))',sep='\n')
    func=int(input())
    if func==0:
            break
    elif func== 1:
            print('1. Исправить добычу в рапорте после проверки значения')
            well=input('Введите № скважины ')
            date=input('Введите дату в формате yyyy-mm-dd')
            new_oil_t=int(input('Введите новое значение рапорта'))
            if not datecheck(date):
                break
            if not wellcheck(well):
                break
            print()
            Azamat.fix_oil(C[well], C, well, date, new_oil_t)

    elif func == 2:
        print('2. Определить по значению добычи, был ли зафиксирован ноль.')
        well = input('Введите № скважины ')
        date = input('Введите дату в формате yyyy-mm-dd')
        if not datecheck(date):
            break
        if not wellcheck(well):
            break
        Diana.is_zero(C[well], date)
    elif func == 3:
        print('\n3. Добавить рапорт с проверкой уникальности пары скважина и дата')
        well = input('Введите № скважины ')
        date = input('Введите дату в формате yyyy-mm-dd')
        new_oil_t = int(input('Введите новое значение рапорта'))
        if not datecheck(date):
            break
        if not wellcheck(well):
            break
        print(C[well].reports)
        Azamat.add_report(C[well], (date, new_oil_t))
        print(C[well].reports)
    elif func == 4:
        print('\n4. Найти рапорт по скважине и дате')
        well = input('Введите № скважины ')
        date = input('Введите дату в формате yyyy-mm-dd')
        if not datecheck(date):
            break
        if not wellcheck(well):
            break
        Azamat.find_report(C[well], C, well, date)

    elif func == 5:
        print('\n5. Удалить выбранный рапорт после подтверждения.')
        well = input('Введите № скважины ')
        date = input('Введите дату в формате yyyy-mm-dd')
        if not datecheck(date):
            break
        if not wellcheck(well):
            break
        print(C[well].reports)
        Diana.delete_report(C[well], date)
        print(C[well].reports)
    elif func == 6:
        print('\n6. Выбрать рапорты за интервал включая границы и отсортировать их по дате.')
        well = input('Введите № скважины ')
        startdate = input('Введите 1 дату в формате yyyy-mm-dd')
        lastdate = input('Введите 2 дату в формате yyyy-mm-dd')
        if not datecheck(startdate):
            break
        if not datecheck(lastdate):
            break
        if not wellcheck(well):
            break
        print(Diana.get_reports_by_period((C[well]), startdate, lastdate))
    elif func == 7:
        print('\n7. Посчитать суммарную добычу и количество рапортов по каждой скважине за период.')
        well = input('Введите № скважины ')
        if not datecheck(date):
            break
        Diana.get_well_summary(C[well])
    elif func == 8:
        print('\n8. Найти пропущенные даты по каждой скважине за период')
        well = input('Введите № скважины ')
        startdate = input('Введите 1 дату в формате yyyy-mm-dd')
        lastdate = input('Введите 2 дату в формате yyyy-mm-dd')
        if not datecheck(startdate):
            break
        if not datecheck(lastdate):
            break
        if not wellcheck(well):
            break
        Azamat.get_miss_dates(C[well], C, startdate, lastdate)
    elif func == 9:
        print('\n9. Определить всех лидеров по добыче за период.')
        well = input('Введите № скважины ')
        startdate = input('Введите 1 дату в формате yyyy-mm-dd')
        lastdate = input('Введите 2 дату в формате yyyy-mm-dd')
        if not datecheck(startdate):
            break
        if not datecheck(lastdate):
            break
        if not wellcheck(well):
            break
        Ainur.prod_leader(C[well], startdate, lastdate, C)
    elif func == 10:
        well = input('Введите № скважины ')
        startdate = input('Введите 1 дату в формате yyyy-mm-dd')
        lastdate = input('Введите 2 дату в формате yyyy-mm-dd')
        if not datecheck(startdate):
            break
        if not datecheck(lastdate):
            break
        if not wellcheck(well):
            break
        print('\n10. Выделить непрерывные интервалы дней с нулевой добычей у выбранной скважины; отсутствие рапорта прерывает интервал.')
        Ainur.zero_prod_periods(C[well], well, C, startdate, lastdate)
    elif func == 11:
        print('\n11. Сравнить среднесуточную добычу двух скважин по датам, за которые есть оба рапорта.')
        well1 = input('Введите № первой скважины ')
        if not wellcheck(well1):
            break
        well2 = input('Введите № второй скважины ')
        if not wellcheck(well2):
            break
        Ainur.avg_prod_comp(C[well2], C, well1, well2)
    elif func == 12:
        print('\n12. Построить календарь по фонду за период: дата, сумма по поступившим рапортам и число отчитавшихся скважин.')
        well = input('Введите № скважины ')
        startdate = input('Введите 1 дату в формате yyyy-mm-dd')
        lastdate = input('Введите 2 дату в формате yyyy-mm-dd')
        if not datecheck(startdate):
            break
        if not datecheck(lastdate):
            break
        if not wellcheck(well):
            break
        Ainur.calendar(C[well], C, startdate, lastdate)
    y=print('Продолжить? 1/0')
    if y==0:
        break