import pandas as pd
class DataCheck:

    def __init__(self):
        self.df = None

    def open_csv(self):
        try:
            name = input('Введите имя файла: ') #тут очевидно
            if name != 'var3.csv': #проверка на нужное название файла, зря что ли файл лежит
                raise ValueError('Проверьте название файла')
            self.df = pd.read_csv(name) #на случай, если откроется
            print('Файл открыт')        
        except (FileNotFoundError, ValueError) as e:
            print(e)  
        except pd.errors.ParserError: #на случай не того, чего надо
            print('Файл не является корректной таблицей')
        except Exception: #это вообще, если не откроется
            print('Не удалось открыть файл')
    def empty(self): #проверка на пустоту или не очень
        try:
            if self.df.empty: 
                raise ValueError  
            print('Файл содержит данные')
        except AttributeError:
            print('Файл не был открыт, невозможно проверить на пустоту')
        except ValueError:
            print('Файл пуст')

    def structure(self):
        try:
            if not isinstance(self.df, pd.DataFrame): #слизано откуда-то при поддержке гуглинга 
                raise TypeError
            print('Структура файла правильная')
        except AttributeError:
            print('Файл не был открыт, невозможно проверить структуру')
        except TypeError:
            print('Неправильная структура файла: ожидается таблица, получен текст')
        
    def header(self, expected): #проверка на шапку талицы со всякими оидаемыми и действительными
        try: #вообще не важно, что в примере были названия столбцов. хотя шапка тоже не звучит, но ладно
            actual = list(self.df.columns)
            if actual != expected:
                raise ValueError
            print('Шапка таблицы корректна')
        except AttributeError:
            print('Файл не был открыт, невозможно проверить шапку таблицы')
        except ValueError:
            print('Ошибка в первом ряду: шапка таблицы не соответствует ожидаемой')
