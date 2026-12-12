from datetime import date, timedelta

class Ainur:
    def __init__(self, well_id: str, report_date: date, oil_t: float):
        self.well_id = well_id
        self.date = report_date
        self.oil_t = oil_t
        self.reports = []
    def prod_leader(self,date1:date,date2:date,dict):
        S=[]
        for i in dict.keys():
            c=0
            print(i)
            s=[k for k in dict[i].reports if date1<=k[0]<=date2]
            c=sum(p[1] for p in s)
            S.append((c,i))
        f=0
        for j in sorted(S):
            f+=1
            print(f'{f}. Скважина {j[1]} - {j[0]} т.')
    def zero_prod_periods(self,well,dict,firstdate:date,lastdate:date):
        days=(lastdate-firstdate).days
        s=[]
        f = 1
        c = 0
        p = 0
        g = 0
        print(well, self.reports)
        for offset in range(days+1):
            i=firstdate +timedelta(days=offset)
            R = next((t for t in sorted(dict[well].reports) if t[0] == i), None)
            try: v=R[1]
            except TypeError:
                v=None
            if v==0:
                    g += 1
                    f=0
            else:
                if f == 0:
                    s.append((i, g))
                    g = 0
                f = 1
        if f == 0:
            s.append((i,g))
        print(i-timedelta(days=g+1), i, g+1)


    def avg_prod_comp(self,dict,well1,well2):
        s1=0
        s2=0
        d=0
        for i in sorted(dict[well1].reports):
            f=next((t for t in sorted(dict[well2].reports) if t[0] == i[0]),None)
            if f!=None:
                s1+=i[1]
                s2+=f[1]
                d+=1
        print(f'Среднесуточная добыча на скважине {well1} за {d} дней: {round(s1/d,2)} тонн в сутки',
              f'Среднесуточная добыча на скважине {well2} за {d} дней: {round(s2/d,2)} тонн в сутки',sep='\n')
    def calendar(self,dict,date1,date2):
        date1=date.fromisoformat(date1)
        date2=date.fromisoformat(date2)
        days=(date2-date1).days
        print('Дата    ','Сумма добычи','Кол-во рапортов')
        for offset in range(days+1):
            i=date1 +timedelta(days=offset)
            c=0
            s=0
            for k in dict.keys():
                for t in dict[k].reports:
                    if t[0]==str(i):
                        s+=t[1]
                        c+=1
            print(i, s, c, sep='         ')
