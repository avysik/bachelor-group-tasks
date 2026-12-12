from diana import Diana
from azamat import Azamat
from ainur import Ainur
import pandas as pd
F=pd.read_csv("seed.csv")
C={}
class User(Diana,Azamat,Ainur):
    def __init__(self,reports):
        self.reports=reports
dates=pd.to_datetime(F['date']).dt.date
firstdate=dates.min()
lastdate=dates.max()
print(firstdate,lastdate)
for s in F.values:
    if s[0] in C.keys():
        C[s[0]].reports.append((s[1],s[2]))
    else:
        C[s[0]]=User([(s[1],s[2])])
    print(s)

print('1. Исправить добычу в рапорте после проверки значения')
Azamat.fix_oil(C['W02'],C,'W01','2026-11-01',6)

print('2. Определить по значению добычи, был ли зафиксирован ноль.')
Diana.is_zero(C['W02'],'2026-11-01')

print('\n3. Добавить рапорт с проверкой уникальности пары скважина и дата',
      C['W02'].reports,sep='\n')

Azamat.add_report(C['W02'],('2026-11-04',14))
Azamat.add_report(C['W02'],('2026-11-05',8))
print(C['W02'].reports)

print('\n4. Найти рапорт по скважине и дате')
Azamat.find_report(C['W01'],C,'W01',"2026-11-01")


print('\n5. Удалить выбранный рапорт после подтверждения.')
print(C['W02'].reports)
Diana.delete_report(C['W02'],'2026-11-04')
print(C['W02'].reports)


print('\n6. Выбрать рапорты за интервал включая границы и отсортировать их по дате.')
print(Diana.get_reports_by_period((C['W02']),'2026-11-02','2026-11-05'))

print('\n7. Посчитать суммарную добычу и количество рапортов по каждой скважине за период.')
Diana.get_well_summary(C["W01"])

print('\n8. Найти пропущенные даты по каждой скважине за период')
Azamat.get_miss_dates(C['W02'],C,"2026-10-29","2026-11-04")

print('\n9. Определить всех лидеров по добыче за период.')
Ainur.prod_leader(C['W01'],"2026-10-29","2026-11-04",C)

print('\n10. Выделить непрерывные интервалы дней с нулевой добычей у выбранной скважины; отсутствие рапорта прерывает интервал.')
Ainur.zero_prod_periods(C['W01'],'W01',C,firstdate,lastdate)

print('\n11. Сравнить среднесуточную добычу двух скважин по датам, за которые есть оба рапорта.')
Ainur.avg_prod_comp(C['W02'],C,'W01','W02')

print('\n12. Построить календарь по фонду за период: дата, сумма по поступившим рапортам и число отчитавшихся скважин.')
Ainur.calendar(C['W02'],C,"2026-10-31","2026-11-06")