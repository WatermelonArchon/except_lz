from datacheck import DataCheck
def main():
    file = DataCheck()
    file.open_csv()
    file.structure()
    file.empty()
    file.header(["Участники гражданского оборота", "Тип операции", "Сумма операции",
                           "Вид расчета","Место оплаты","Терминал оплаты","Дата оплаты","Время оплаты",
                           "Результат операции", "Cash-back","Сумма cash-back"])  
if __name__ == "__main__":
    main()