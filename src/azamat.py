import datetime
from datetime import date, timedelta
import pandas as pd

class Azamat:
    def __init__(self, well_id: str, report_date: date, oil_t: float):
        self.well_id = well_id
        self.date = report_date
        self.oil_t = oil_t
        self.reports = []

    # 1. Исправить добычу в рапорте после проверки значения
    def fix_oil(self,dict,well,date, new_oil_t: float):
        if new_oil_t < 0:
            print('Значение не подходит')
            return False
        R=next((t for t in sorted(dict[well].reports) if t[0] == date), None)[1]
        print(date,R)
        dict[well].reports.remove((date,R))
        dict[well].reports.append((date,new_oil_t))
        print('Рапорт исправлен')
        print(date,new_oil_t)
        return True

    # 3. Добавить рапорт с проверкой уникальности пары скважина и дата
    def add_report(self, report):
        for i in self.reports:
            if i[0] == report[0] and i[1] == report[1]:
                return False
        self.reports.append(report)
        return True

    # 4. Найти рапорт по скважине и дате
    def find_report(self, dict, well: str, date: date):
        for report in dict[well].reports:
            if report[0] == date:
                print(f'Рапорт найден: {report}')
                return True
        print('Рапорт не найден')
        return None

    # 8. Найти пропущенные даты по каждой скважине за период
    def get_miss_dates(self,dict, start_date: date, end_date: date):
        wells = sorted(dict.keys())
        end_date=date.fromisoformat(end_date)
        all_dates = []
        current = date.fromisoformat(start_date)
        while current <= end_date:
            all_dates.append(current)
            current += timedelta(days=1)

        miss_by_well = {}
        for well in wells:
            miss = []
            for day in all_dates:
                for report in dict[well].reports:
                    if report[0] == day:
                        break
                else: miss.append(str(day))
            miss_by_well[well] = miss
            print(well, sorted(miss_by_well[well]))