class Date:
    daysInMonth = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31, 29)

    def __init__(self, day, month, year):
        if (month > 12 or month < 1):
            raise Exception("this month incorrect")

        days = self.getMaxDay(month, year)

        if (day > days or day < 1):
            raise Exception("Value of day incorrect")

        self.day = day
        self.month = month
        self.year = year

    def countNumberDayOfYear(self):
        if (self.month == 1):
            return self.day

        result = self.day
        for i in range(0, self.month - 1, 1):
            result += self.getMaxDay(i + 1, self.year)
        return result

    @staticmethod
    def countNumberDayOfMonth(month, year):
        return Date.getMaxDay(month, year)

    @staticmethod
    def isLeapYear(year):
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @staticmethod
    def getMaxDay(month, year):
        if (Date.isLeapYear(year)):
            if (month == 2):
                return 29
            return Date.daysInMonth[month - 1]
        return Date.daysInMonth[month - 1]


date1 = Date(15, 2, 2022)
print(date1.countNumberDayOfYear())
print(Date.countNumberDayOfMonth(2, 2022))
print(date1.countNumberDayOfMonth(12, 2022))