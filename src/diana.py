class Diana:
    def __init__(self):
        pass

    def is_zero(self, date):
        a = next(t for t in sorted(self.reports) if t[0] == date)
        if a[1] == 0:
            print('Рапорт нулевой')
        print('Рапорт ненулевой',(a[0],a[1]))

    def delete_report(self, date):
        for report in self.reports:
            if report[0] == date:
                self.reports.remove((report[0],report[1]))
                return True
        return False

    def get_reports_by_period(self, start_date, end_date):
        result = []
        for report in sorted(self.reports):
            if start_date <= report[0] <= end_date:
                result.append((report[0],report[1]))
        return result

    def get_well_summary(self):
        total_oil = 0
        report_count = 0

        for report in self.reports:
            total_oil += report[1]
            report_count += 1

        print( f'Суммарная добыча: {total_oil}, кол-во рапортов: {report_count}')